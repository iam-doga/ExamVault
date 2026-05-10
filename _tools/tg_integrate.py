#!/usr/bin/env python3
"""
Integrate verified problems into existing IRDAI Phase 1 quant subtype files.

For each subtype file at ~/ExamVault/IRDAI/Phase1/quant/<topic>/<subtype>.md:
    1. Read existing content.
    2. Keep: frontmatter, header, status checklist, "## The shortcut",
       "## Worked examples (5)", "## Common traps".
    3. Replace: "## Practice — Easy/Moderate/Hard tier" sections + answer key.
    4. Insert verified problems classified to this subtype, tiered by
       filename hint:
            "prelims"   in PDF name      -> Easy tier
            "mains"     in PDF name      -> Hard tier
            otherwise (Topic-Wise Bundle) -> Moderate tier
    5. Update frontmatter:  verified: 2026-05-10, source_count, etc.
    6. Append a provenance footer listing channel + msg_ids used.

Caps per tier: 25 (configurable). If verified pool is small, the script
takes everything available without artificial inflation.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

VERIFIED_DATE = "2026-05-10"
TIER_CAP = 25

# Map classified topic dir name -> ExamVault topic dir name (they match)
EXAMVAULT_QUANT = Path.home() / "ExamVault/IRDAI/Phase1/quant"
CLASSIFIED_ROOT = Path.home() / "ExamVault/_tools/tg_staging/classified"


# ---------------------------------------------------------------------------
# Section parsing
# ---------------------------------------------------------------------------

FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)


def split_sections(text: str) -> tuple[str, dict[str, str]]:
    """
    Split a subtype markdown file into (frontmatter_block, sections).
    Sections keyed by their `## Heading` line (without the ## prefix).
    Pre-section content (everything before the first `## `) is keyed as "_intro".
    """
    fm_match = FRONTMATTER_RE.match(text)
    if fm_match:
        fm_block = fm_match.group(0)
        body = text[fm_match.end():]
    else:
        fm_block = ""
        body = text

    parts = re.split(r"^(## .+?)$", body, flags=re.MULTILINE)
    sections: dict[str, str] = {"_intro": parts[0]}
    for i in range(1, len(parts), 2):
        heading_line = parts[i].strip()
        content = parts[i + 1] if i + 1 < len(parts) else ""
        sections[heading_line] = content
    return fm_block, sections


def update_frontmatter(fm_block: str, *, verified_date: str,
                        source_total: int, full_count: int,
                        sources: list[str]) -> str:
    """Edit YAML frontmatter in-place. Adds/updates verified fields."""
    if not fm_block:
        return fm_block
    inner = fm_block.strip("-\n")
    lines = inner.splitlines()

    fields_to_set = {
        "verified": verified_date,
        "verified_problems": str(source_total),
        "verified_full_records": str(full_count),
        "verified_sources": ", ".join(sources) or "GUIDELY (-1002165430680)",
    }
    seen: set[str] = set()
    new_lines: list[str] = []
    for line in lines:
        m = re.match(r"^([\w_]+):\s*", line)
        if m and m.group(1) in fields_to_set:
            new_lines.append(f"{m.group(1)}: {fields_to_set[m.group(1)]}")
            seen.add(m.group(1))
        else:
            new_lines.append(line)
    for key, value in fields_to_set.items():
        if key not in seen:
            new_lines.append(f"{key}: {value}")
    return "---\n" + "\n".join(new_lines) + "\n---\n"


# ---------------------------------------------------------------------------
# Tiering
# ---------------------------------------------------------------------------

def tier_for_problem(p: dict) -> str:
    name = (p.get("pdf_file") or "").lower()
    caption = (p.get("caption") or "").lower()
    blob = f"{name} {caption}"
    if "prelims" in blob:
        return "easy"
    if "mains" in blob:
        return "hard"
    return "moderate"


def question_oneliner(question: str, max_chars: int = 380) -> str:
    """Collapse internal newlines, trim length, normalise whitespace."""
    one = re.sub(r"\s+", " ", question).strip()
    if len(one) > max_chars:
        one = one[: max_chars - 1] + "…"
    return one


def options_inline(options: dict) -> str:
    if not options:
        return ""
    parts = [f"({k.lower()}) {v}" for k, v in sorted(options.items())]
    return "  ".join(parts)


def short_pdf_label(pdf_file: str) -> str:
    """Strip the "msg<id>__" prefix and trailing identifier noise."""
    cleaned = re.sub(r"^msg\d+__", "", pdf_file)
    cleaned = re.sub(r"_\d{14}", "", cleaned)
    cleaned = cleaned.replace(".pdf", "").replace("_", " ")
    return cleaned[:65]


def render_problem_line(idx: int, p: dict) -> str:
    q = question_oneliner(p["question"])
    opts = options_inline(p.get("options") or {})
    pdf_label = short_pdf_label(p.get("pdf_file") or "?")
    msg_id = p.get("msg_id")
    src = f"GUIDELY msg{msg_id}: {pdf_label}"
    if opts:
        return f"> {idx}. {q}  \n>     {opts}  *({src})*"
    return f"> {idx}. {q}  *({src})*"


def render_answer_line(idx: int, p: dict) -> str:
    letter = p.get("answer_letter")
    sol = (p.get("solution") or "").strip()
    if sol:
        sol_one = question_oneliner(sol, max_chars=200)
    else:
        sol_one = ""
    if letter and sol_one:
        return f"> {idx}. **{letter}** — {sol_one}"
    if letter:
        return f"> {idx}. **{letter}**"
    return f"> {idx}. (answer not parsed — see source PDF)"


def render_practice_section(title: str, hint: str, problems: list[dict]) -> str:
    if not problems:
        return f"## {title}\n\n> _No verified problems classified to this tier yet — see [[../_index|topic index]] for cross-tier drilling._\n\n"
    body = f"## {title}\n\n> [!practice]- {hint}\n"
    for i, p in enumerate(problems, start=1):
        body += render_problem_line(i, p) + "\n>\n"
    body = body.rstrip("\n>\n")
    return body + "\n\n"


def render_answers_block(problems: list[dict]) -> str:
    if not problems:
        return ""
    body = "## Answer key\n\n> [!success]- Click to reveal\n"
    for i, p in enumerate(problems, start=1):
        body += render_answer_line(i, p) + "\n"
    return body + "\n"


def render_provenance(channel_msg_pairs: list[tuple[str, int]]) -> str:
    """Footer listing channels + msg_ids used."""
    if not channel_msg_pairs:
        return ""
    body = "## Verified sources\n\n"
    body += "All practice problems above were sourced from prep-brand Telegram channels and parsed via `tg_download.py` + `tg_parse.py`.\n\n"
    body += "**Channels:**\n\n"
    by_channel: dict[str, list[int]] = {}
    for ch, mid in channel_msg_pairs:
        by_channel.setdefault(ch or "?", []).append(mid)
    for ch, ids in by_channel.items():
        ids_sorted = sorted(set(ids))
        head = f"- {ch}: "
        snippet = ", ".join(f"msg{i}" for i in ids_sorted[:10])
        if len(ids_sorted) > 10:
            snippet += f", … (+{len(ids_sorted) - 10} more)"
        body += head + snippet + "\n"
    return body + "\n"


# ---------------------------------------------------------------------------
# Per-file integration
# ---------------------------------------------------------------------------

def integrate_subtype(topic_dir: str, subtype_file_stem: str) -> dict:
    md_path = EXAMVAULT_QUANT / topic_dir / f"{subtype_file_stem}.md"
    classified_path = CLASSIFIED_ROOT / topic_dir / f"{subtype_file_stem}.jsonl"

    if not md_path.exists():
        return {"error": "md file missing", "path": str(md_path)}
    if not classified_path.exists():
        return {
            "subtype": f"{topic_dir}/{subtype_file_stem}",
            "status": "no_verified_problems",
            "note": "no classified pool — file left untouched",
        }

    text = md_path.read_text()
    fm_block, sections = split_sections(text)

    problems = [json.loads(line) for line in classified_path.read_text().splitlines() if line.strip()]
    # Sort: full records first, then partials; within each, by msg_id
    problems.sort(key=lambda p: (not p.get("has_full_record"), -(p.get("msg_id") or 0)))

    # Tier and cap
    tiered: dict[str, list[dict]] = {"easy": [], "moderate": [], "hard": []}
    for p in problems:
        tier = tier_for_problem(p)
        if len(tiered[tier]) < TIER_CAP:
            tiered[tier].append(p)

    # Concatenate for answer-key — index alignment is per-tier
    all_used: list[dict] = tiered["easy"] + tiered["moderate"] + tiered["hard"]
    full_count = sum(1 for p in all_used if p.get("has_full_record"))

    # Channel/msg pairs for provenance
    pairs = [(p.get("channel_name") or "GUIDELY (-1002165430680)", p.get("msg_id") or 0)
             for p in all_used]

    # Updated frontmatter
    new_fm = update_frontmatter(
        fm_block,
        verified_date=VERIFIED_DATE,
        source_total=len(all_used),
        full_count=full_count,
        sources=sorted({pair[0] for pair in pairs}),
    )

    # Compose new content
    parts: list[str] = [new_fm]
    parts.append(sections.get("_intro", ""))

    keep_headings = (
        "## The shortcut",
        "## Worked examples (5)",
        "## Common traps",
    )
    drop_headings = (
        "## Practice — Easy tier (15)",
        "## Practice — Moderate tier (20)",
        "## Practice — Hard tier (10)",
        "## Answer key",
        "## Sources cross-referenced",
    )

    # Render in canonical order
    if "## The shortcut" in sections:
        parts.append("## The shortcut\n" + sections["## The shortcut"])
    if "## Worked examples (5)" in sections:
        parts.append("## Worked examples (5)\n" + sections["## Worked examples (5)"])

    parts.append(render_practice_section(
        f"Verified practice — Easy tier ({len(tiered['easy'])})",
        "Click to expand — Prelims-level problems",
        tiered["easy"],
    ))
    parts.append(render_practice_section(
        f"Verified practice — Moderate tier ({len(tiered['moderate'])})",
        "Click to expand — Topic-Wise Bundle problems",
        tiered["moderate"],
    ))
    parts.append(render_practice_section(
        f"Verified practice — Hard tier ({len(tiered['hard'])})",
        "Click to expand — Mains-level problems (over-train)",
        tiered["hard"],
    ))

    parts.append(render_answers_block(all_used))

    if "## Common traps" in sections:
        parts.append("## Common traps\n" + sections["## Common traps"])

    parts.append(render_provenance(pairs))

    new_text = "".join(parts)
    md_path.write_text(new_text)

    return {
        "subtype": f"{topic_dir}/{subtype_file_stem}",
        "status": "rewritten",
        "easy": len(tiered["easy"]),
        "moderate": len(tiered["moderate"]),
        "hard": len(tiered["hard"]),
        "full_records": full_count,
        "available_pool": len(problems),
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dry-run", action="store_true", help="Preview without writing")
    args = ap.parse_args()

    if args.dry_run:
        print("DRY RUN — not writing files")
        return

    results: list[dict] = []
    for topic_dir in sorted(EXAMVAULT_QUANT.iterdir()):
        if not topic_dir.is_dir():
            continue
        topic_name = topic_dir.name
        if topic_name == "12_di":
            continue  # DI is verified separately per memory
        for md in sorted(topic_dir.glob("*.md")):
            if md.name.startswith("_"):
                continue
            stem = md.stem
            r = integrate_subtype(topic_name, stem)
            results.append(r)

    summary_path = CLASSIFIED_ROOT / "_integration_summary.json"
    summary_path.write_text(json.dumps(results, indent=2, ensure_ascii=False))

    rewritten = [r for r in results if r.get("status") == "rewritten"]
    untouched = [r for r in results if r.get("status") != "rewritten"]
    print(f"Rewrote {len(rewritten)} subtype files")
    print(f"Untouched (no verified pool): {len(untouched)}")
    for r in untouched:
        print(f"  - {r.get('subtype')}: {r.get('status')}")
    print(f"Summary: {summary_path}")


if __name__ == "__main__":
    main()
