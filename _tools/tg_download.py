#!/usr/bin/env python3
"""
Telegram channel downloader. Reuses the mcp-telegram session (no re-auth).

Why a separate session copy: the live MCP server holds the canonical session
file open. SQLite-backed Telethon sessions don't tolerate two concurrent
processes well, so we duplicate the .session file to a sibling and connect
through the copy. Both auths share the same DC + auth_key — no re-login.

Per run, writes a manifest.json alongside the downloads recording:
    msg_id, channel_id, channel_name, caption, file_name, size, sha256,
    downloaded_at, target_path

Run inside the mcp-telegram uv venv:
    /home/davinci/.local/share/uv/tools/mcp-telegram/bin/python tg_download.py \\
        --channel -1002036892272 --query ratio --limit 300 --out ./tg_staging/maths_hero_ratio
"""
from __future__ import annotations

import argparse
import asyncio
import datetime as dt
import hashlib
import json
import os
import shutil
from pathlib import Path

from telethon import TelegramClient
from telethon.tl.types import DocumentAttributeFilename

CANONICAL_SESSION = Path.home() / ".local/state/mcp-telegram/mcp_telegram_session.session"
SESSION_DIR = Path.home() / ".local/state/mcp-telegram"


def load_credentials() -> tuple[str, str]:
    api_id = os.environ.get("TELEGRAM_API_ID")
    api_hash = os.environ.get("TELEGRAM_API_HASH")
    if api_id and api_hash:
        return api_id, api_hash
    claude_json = Path.home() / ".claude.json"
    if claude_json.exists():
        data = json.loads(claude_json.read_text())
        for server in (data.get("mcpServers", {}) or {}).values():
            env = (server or {}).get("env") or {}
            if "TELEGRAM_API_ID" in env and "TELEGRAM_API_HASH" in env:
                return env["TELEGRAM_API_ID"], env["TELEGRAM_API_HASH"]
    raise SystemExit("TELEGRAM_API_ID / TELEGRAM_API_HASH not found in env or ~/.claude.json")


def ensure_session_copy(suffix: str = "dl") -> Path:
    """
    Copy canonical session to a per-suffix sibling so parallel runs don't
    contend on the SQLite lock. Each suffix gets its own .session file but
    shares the underlying auth_key.
    """
    if not CANONICAL_SESSION.exists():
        raise SystemExit(f"Canonical session not found at {CANONICAL_SESSION}")
    target = SESSION_DIR / f"mcp_telegram_session_{suffix}.session"
    if (not target.exists()
            or target.stat().st_mtime < CANONICAL_SESSION.stat().st_mtime):
        shutil.copy2(CANONICAL_SESSION, target)
    return target.with_suffix("")


def matched_filename(msg, extensions: tuple[str, ...]) -> str | None:
    if not msg.document:
        return None
    for attr in msg.document.attributes:
        if isinstance(attr, DocumentAttributeFilename):
            if attr.file_name and attr.file_name.lower().endswith(extensions):
                return attr.file_name
    return None


def safe_name(name: str, max_len: int = 80) -> str:
    cleaned = name.replace("/", "_").replace("\\", "_").replace("\n", " ").strip()
    return cleaned[:max_len]


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


async def run(args: argparse.Namespace) -> None:
    api_id, api_hash = load_credentials()
    session_path = ensure_session_copy(args.session_suffix)
    out_dir = Path(args.out).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    extensions = tuple(e.strip().lower() for e in args.extensions.split(",") if e.strip())

    client = TelegramClient(str(session_path), api_id, api_hash)
    await client.connect()
    if not await client.is_user_authorized():
        await client.disconnect()
        raise SystemExit("Session not authorized. Re-run mcp-telegram sign-in.")

    try:
        entity = await client.get_entity(args.channel)
        channel_name = getattr(entity, "title", None) or getattr(entity, "username", None) or str(args.channel)
    except Exception as exc:  # noqa: BLE001
        channel_name = str(args.channel)
        print(f"WARN  could not resolve channel name: {exc}")

    iter_kwargs: dict = {"entity": args.channel, "limit": args.limit}
    if args.query:
        iter_kwargs["search"] = args.query

    seen = downloaded = skipped = empty = 0
    manifest: list[dict] = []

    print(f"Channel {args.channel} '{channel_name}' | query={args.query!r} | limit={args.limit} | ext={extensions}")
    print(f"Out: {out_dir}")
    print("-" * 70)

    async for msg in client.iter_messages(**iter_kwargs):
        seen += 1
        fname = matched_filename(msg, extensions)
        if not fname:
            continue
        caption = (msg.text or "").strip()
        caption_slug = safe_name(caption.split("\n")[0], max_len=60) if caption else ""
        target = out_dir / f"msg{msg.id:>09}__{safe_name(fname, max_len=80)}"
        if target.exists():
            skipped += 1
            continue
        size_kb = (msg.document.size or 0) // 1024
        if msg.document.size == 0:
            empty += 1
            print(f"  SKIP msg{msg.id} 0-byte file")
            continue
        print(f"  DL   msg{msg.id:>9}  {size_kb:>6} KB  {fname}  | caption: {caption_slug[:40]!r}")
        try:
            await client.download_media(msg, file=str(target))
            digest = sha256_of(target)
            manifest.append({
                "msg_id": msg.id,
                "channel_id": args.channel,
                "channel_name": channel_name,
                "caption": caption,
                "file_name": fname,
                "target_path": str(target),
                "size_bytes": target.stat().st_size,
                "sha256": digest,
                "downloaded_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            })
            downloaded += 1
        except Exception as exc:  # noqa: BLE001
            print(f"  ERR  msg{msg.id}: {exc}")

    await client.disconnect()
    manifest_path = out_dir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False))
    print("-" * 70)
    print(f"Scanned {seen} messages | Downloaded {downloaded} | Skipped (existing) {skipped} | Empty {empty}")
    print(f"Manifest: {manifest_path}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--channel", type=int, required=True)
    ap.add_argument("--query", default=None)
    ap.add_argument("--limit", type=int, default=300)
    ap.add_argument("--out", required=True)
    ap.add_argument("--extensions", default=".pdf,.docx")
    ap.add_argument("--session-suffix", default="dl",
                    help="Per-run session copy suffix (use unique values for parallel runs)")
    asyncio.run(run(ap.parse_args()))


if __name__ == "__main__":
    main()
