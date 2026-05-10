#!/usr/bin/env python3
"""
PDF -> structured-problems extractor for staged Telegram PDFs.

Targets bank-exam prep PDFs from GUIDELY and similar channels. Strips
Devanagari (Hindi) at character level. Handles two answer-key conventions:

    Inline:   "<n>. Questions\\nAnswer: <letter>\\n<solution>"
    Tabular:  "<n> (a)  <n+1> (b)  <n+2> (c) ..." appended at end-of-PDF

Output: JSONL, one record per problem, with question + options + answer +
optional inline solution and full provenance from the manifest.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path

DEVANAGARI_CHARS_RE = re.compile(r"[ऀ-ॿ]+")
PROBLEM_HEADER_RE = re.compile(r"^\s*(\d+)\s*[\.\)]\s+(?:Questions?\s*)?$", re.MULTILINE)
PROBLEM_HEADER_INLINE_RE = re.compile(r"^\s*(\d+)\s*[\.\)]\s+(.+)$", re.MULTILINE)

# Options: (a), a., a) etc. Lowercase or uppercase.
OPTION_RE = re.compile(r"^\s*\(?([a-eA-E])\)?\.?\s+(.+?)$", re.MULTILINE)

FOOTER_PATTERNS = [
    re.compile(r"PDF Course Subscription.*$", re.MULTILINE),
    re.compile(r"Page \d+\s*Of\s*\d+", re.MULTILINE),
    re.compile(r"Topic-Wise Bundle Course", re.MULTILINE),
    re.compile(r"All in One Subscription.*$", re.MULTILINE),
    re.compile(r"^\s*www\.[a-z0-9.-]+\.com.*$", re.MULTILINE | re.IGNORECASE),
]
ANSWER_LETTER_INLINE_RE = re.compile(r"^\s*Answer\s*[:.]?\s*\(?([A-Ea-e])\)?\s*$",
                                       re.MULTILINE | re.IGNORECASE)
# End-of-pdf table: "1 (c)  2 (d)  3 (b)" or "1 c  2 d  3 b"
ANSWER_TABLE_ENTRY_RE = re.compile(r"\b(\d{1,3})\s*\(?\s*([a-eA-E])\s*\)")


def strip_devanagari(text: str) -> str:
    """Remove Devanagari characters in-place; collapse residual whitespace."""
    return DEVANAGARI_CHARS_RE.sub("", text)


def strip_noise(text: str) -> str:
    out = strip_devanagari(text)
    for pat in FOOTER_PATTERNS:
        out = pat.sub("", out)
    out = re.sub(r"[ \t]{3,}", "  ", out)
    out = re.sub(r"\n{3,}", "\n\n", out)
    return out.strip()


def pdftotext(pdf: Path) -> str:
    try:
        r = subprocess.run(
            ["pdftotext", "-layout", "-q", str(pdf), "-"],
            check=True, capture_output=True, text=True, timeout=60,
        )
        return r.stdout
    except subprocess.SubprocessError as exc:
        return f"<<PDFTOTEXT_ERROR: {exc}>>"


def extract_answer_table(cleaned: str) -> dict[int, str]:
    """
    Find an end-of-PDF answer-key table. The strongest signal is a contiguous
    run of `<n> (<letter>)` entries — at least 8 consecutive matches with
    monotonic-ish numbering.
    """
    matches = list(ANSWER_TABLE_ENTRY_RE.finditer(cleaned))
    if not matches:
        return {}
    # Find the largest contiguous block of monotone-numbered hits
    best_start = best_end = 0
    cur_start = 0
    for i in range(1, len(matches)):
        n_prev = int(matches[i - 1].group(1))
        n_cur = int(matches[i].group(1))
        # Allow 1-50 jumps to tolerate column-formatted answer tables
        if not (0 <= n_cur - n_prev <= 50):
            if i - cur_start > best_end - best_start:
                best_start, best_end = cur_start, i
            cur_start = i
    if len(matches) - cur_start > best_end - best_start:
        best_start, best_end = cur_start, len(matches)

    if best_end - best_start < 8:
        return {}
    table: dict[int, str] = {}
    for m in matches[best_start:best_end]:
        try:
            n = int(m.group(1))
        except ValueError:
            continue
        letter = m.group(2).upper()
        if n not in table:
            table[n] = letter
    return table


def segment_blocks(cleaned: str) -> dict[int, list[str]]:
    """Group bodies of `<n>. ...` blocks by problem number."""
    headers: list[tuple[int, int, int]] = []
    for m in PROBLEM_HEADER_RE.finditer(cleaned):
        try:
            num = int(m.group(1))
        except ValueError:
            continue
        headers.append((num, m.end(), m.start()))
    if not headers:
        for m in PROBLEM_HEADER_INLINE_RE.finditer(cleaned):
            try:
                num = int(m.group(1))
            except ValueError:
                continue
            headers.append((num, m.start(2), m.start()))

    headers.sort(key=lambda t: t[2])
    by_num: dict[int, list[str]] = {}
    for i, (num, body_start, _) in enumerate(headers):
        end = headers[i + 1][2] if i + 1 < len(headers) else len(cleaned)
        body = cleaned[body_start:end].strip()
        body = re.sub(r"^\s*Questions?\s*\n+", "", body, count=1)
        if body:
            by_num.setdefault(num, []).append(body)
    return by_num


def is_answer_block(body: str) -> bool:
    head = body[:100]
    return bool(ANSWER_LETTER_INLINE_RE.search(head))


def extract_options(body: str) -> dict[str, str]:
    options: dict[str, str] = {}
    for m in OPTION_RE.finditer(body):
        letter = m.group(1).upper()
        text = m.group(2).strip()
        if letter not in options and 1 <= len(text) <= 200:
            options[letter] = text
    return options


def split_question_options(body: str) -> tuple[str, dict[str, str]]:
    options = extract_options(body)
    first_opt = OPTION_RE.search(body)
    question = body[: first_opt.start()].strip() if first_opt else body.strip()
    question = re.sub(r"[ \t]{2,}", " ", question)
    question = re.sub(r"\n{3,}", "\n\n", question).strip()
    return question, options


def parse_answer_inline(body: str) -> tuple[str | None, str]:
    m = ANSWER_LETTER_INLINE_RE.search(body)
    if not m:
        return None, body.strip()
    return m.group(1).upper(), body[m.end():].strip()


def parse_pdf(pdf: Path, manifest_lookup: dict[int, dict]) -> list[dict]:
    msg_id_match = re.match(r"msg(\d+)__", pdf.name)
    msg_id = int(msg_id_match.group(1)) if msg_id_match else None
    meta = manifest_lookup.get(msg_id, {})

    raw = pdftotext(pdf)
    if raw.startswith("<<PDFTOTEXT_ERROR"):
        return [{"error": raw, "pdf": pdf.name, "msg_id": msg_id}]
    if len(raw.strip()) < 100:
        return []

    cleaned = strip_noise(raw)
    answer_table = extract_answer_table(cleaned)
    by_num = segment_blocks(cleaned)

    problems: list[dict] = []
    for num, bodies in sorted(by_num.items()):
        question_body = None
        answer_body = None
        for body in bodies:
            if is_answer_block(body):
                answer_body = body
            elif extract_options(body):
                question_body = body
            elif question_body is None:
                question_body = body
        if question_body is None:
            continue

        question, options = split_question_options(question_body)
        if len(question) < 20:
            continue

        # Prefer inline answer; fall back to end-of-pdf answer table
        inline_letter, inline_solution = (None, "")
        if answer_body:
            inline_letter, inline_solution = parse_answer_inline(answer_body)

        answer_letter = inline_letter or answer_table.get(num)
        solution = inline_solution
        answer_source = "inline" if inline_letter else ("table" if answer_letter else None)

        problems.append({
            "msg_id": msg_id,
            "channel_id": meta.get("channel_id"),
            "channel_name": meta.get("channel_name"),
            "pdf_file": pdf.name,
            "caption": (meta.get("caption") or "")[:200],
            "problem_number_in_pdf": num,
            "question": question,
            "options": options,
            "option_count": len(options),
            "answer_letter": answer_letter,
            "answer_source": answer_source,
            "solution": solution,
            "has_full_record": bool(options) and answer_letter is not None,
        })
    return problems


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--staging", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    staging = Path(args.staging).expanduser().resolve()
    out_path = Path(args.out).expanduser().resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    report_path = out_path.with_suffix(".report.txt")

    manifest_lookup: dict[int, dict] = {}
    for manifest in staging.rglob("manifest.json"):
        if "_dropped" in manifest.parts:
            continue
        for entry in json.loads(manifest.read_text()):
            manifest_lookup[entry["msg_id"]] = entry

    pdfs = [p for p in sorted(staging.rglob("*.pdf"))
            if "_dropped" not in p.parts]
    print(f"Found {len(pdfs)} kept PDFs across {staging}")

    total_problems = total_full = 0
    answer_inline_count = answer_table_count = answer_none_count = 0
    pdf_summaries: list[tuple[str, int, int]] = []
    with out_path.open("w") as fout:
        for pdf in pdfs:
            problems = parse_pdf(pdf, manifest_lookup)
            full = sum(1 for p in problems if p.get("has_full_record"))
            kept = 0
            for p in problems:
                if "error" in p:
                    continue
                fout.write(json.dumps(p, ensure_ascii=False) + "\n")
                kept += 1
                src = p.get("answer_source")
                if src == "inline":
                    answer_inline_count += 1
                elif src == "table":
                    answer_table_count += 1
                else:
                    answer_none_count += 1
            pdf_summaries.append((pdf.name, kept, full))
            total_problems += kept
            total_full += full

    with report_path.open("w") as fr:
        fr.write(f"Staging: {staging}\nOutput: {out_path}\nPDFs: {len(pdfs)}\n")
        fr.write(f"Total parsed problems: {total_problems}\n")
        fr.write(f"  Full records (Q+options+answer): {total_full}\n")
        fr.write(f"  Answer source — inline: {answer_inline_count}\n")
        fr.write(f"                  table:  {answer_table_count}\n")
        fr.write(f"                  none:   {answer_none_count}\n")
        fr.write(f"Average problems/PDF: {total_problems / max(len(pdfs), 1):.1f}\n\n")
        fr.write("PER-PDF COUNTS  (kept / full)\n")
        for name, kept, full in sorted(pdf_summaries, key=lambda t: -t[1]):
            fr.write(f"  {kept:>4} / {full:>4}   {name}\n")

    print(f"Wrote {total_problems} problems ({total_full} full) to {out_path}")
    print(f"Report: {report_path}")


if __name__ == "__main__":
    main()
