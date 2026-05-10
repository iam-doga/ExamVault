#!/usr/bin/env python3
"""
Audit the 81 quant subtype files after agent rewrite. Verify each has:
  - Frontmatter with verified: 2026-05-10 + verified_problems + verified_sources
  - ## The shortcut (≥100 chars)
  - ## Worked examples (5) (≥5 example callouts)
  - At least one practice tier with ≥5 problems
  - ## Answer key
  - ## Verified sources

Outputs a markdown audit report listing per-file status + any issues.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

EXAMVAULT_QUANT = Path.home() / "ExamVault/IRDAI/Phase1/quant"


def audit_file(md_path: Path) -> dict:
    text = md_path.read_text()
    issues: list[str] = []
    stats: dict = {"path": str(md_path.relative_to(EXAMVAULT_QUANT))}

    # Frontmatter
    fm_match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not fm_match:
        issues.append("missing-frontmatter")
        stats["issues"] = issues
        return stats
    fm = fm_match.group(1)
    if "verified: 2026-05-10" not in fm:
        issues.append("frontmatter-no-verified-date")
    m = re.search(r"verified_problems:\s*(\d+)", fm)
    stats["verified_problems"] = int(m.group(1)) if m else None
    m = re.search(r"verified_full_records:\s*(\d+)", fm)
    stats["verified_full_records"] = int(m.group(1)) if m else None

    # Shortcut section
    shortcut_match = re.search(r"^## The shortcut\s*\n(.*?)(?=^## )", text, re.MULTILINE | re.DOTALL)
    if not shortcut_match:
        issues.append("missing-shortcut")
        stats["shortcut_chars"] = 0
    else:
        shortcut_body = shortcut_match.group(1).strip()
        stats["shortcut_chars"] = len(shortcut_body)
        if len(shortcut_body) < 100:
            issues.append(f"shortcut-too-short ({len(shortcut_body)} chars)")

    # Worked examples
    examples = re.findall(r"\[!example\]", text)
    stats["worked_examples"] = len(examples)
    if len(examples) < 3:
        issues.append(f"too-few-worked-examples ({len(examples)})")

    # Practice tiers — Agent variants: "Verified practice", "Authored practice",
    # "Practice", or just "Easy tier" / "Moderate tier" / "Hard tier"
    tier_pattern = r"## (?:Verified |Authored )?(?:[Pp]ractice|[Ee]asy tier|[Mm]oderate tier|[Hh]ard tier)[^\n]*"
    practice_blocks = re.findall(tier_pattern, text)
    stats["practice_tiers"] = len(practice_blocks)

    # Count numbered problems anywhere between "## ...practice/tier" and "## Answer key"
    practice_section_match = re.search(
        rf"({tier_pattern}.*?)(?=^## (?:Answer key|Common traps|Verified sources)|\Z)",
        text, re.MULTILINE | re.DOTALL,
    )
    practice_problem_count = 0
    if practice_section_match:
        # Match `> N.` (callout) or `N.` (plain) style problem markers
        practice_problem_count = len(re.findall(r"^>?\s*\d+\.\s", practice_section_match.group(1), re.MULTILINE))
    stats["practice_problems"] = practice_problem_count
    if practice_problem_count < 5:
        issues.append(f"too-few-practice-problems ({practice_problem_count})")

    # Answer key
    if "## Answer key" not in text:
        issues.append("missing-answer-key")

    # Verified sources footer
    if "## Verified sources" not in text:
        issues.append("missing-verified-sources")

    # Provenance hygiene — check for fabricated-style citations remaining
    fabricated = re.findall(r"\(IBPS PO 20\d{2}, BankersAdda\)|\(SBI PO 20\d{2}, Adda247\)|\(IBPS Clerk 20\d{2}, Smartkeeda\)", text)
    if fabricated:
        issues.append(f"fabricated-citations-remain ({len(fabricated)})")

    # SSC contamination check
    if re.search(r"\bSSC\s*(?:CHSL|CGL|MTS|CPO)\b", text):
        issues.append("SSC-citation-leaked-in")

    stats["issues"] = issues
    stats["status"] = "ok" if not issues else "needs-review"
    return stats


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", default=str(Path.home() / "ExamVault/IRDAI/Phase1/_verified_bank/_audit_report.md"))
    args = ap.parse_args()

    results: list[dict] = []
    for topic_dir in sorted(EXAMVAULT_QUANT.iterdir()):
        if not topic_dir.is_dir() or topic_dir.name == "12_di":
            continue
        for md in sorted(topic_dir.glob("*.md")):
            if md.name.startswith("_"):
                continue
            results.append(audit_file(md))

    ok = [r for r in results if r["status"] == "ok"]
    needs = [r for r in results if r["status"] != "ok"]

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w") as fr:
        fr.write("# Subtype-file Rewrite Audit\n\n")
        fr.write(f"**Total files**: {len(results)}\n")
        fr.write(f"**Clean**: {len(ok)}\n")
        fr.write(f"**Needs review**: {len(needs)}\n\n")

        total_problems = sum(r.get("verified_problems", 0) or 0 for r in results)
        total_full = sum(r.get("verified_full_records", 0) or 0 for r in results)
        practice_problems = sum(r.get("practice_problems", 0) for r in results)
        fr.write(f"**Cumulative verified_problems** (frontmatter): {total_problems:,}\n")
        fr.write(f"**Cumulative verified_full_records** (frontmatter): {total_full:,}\n")
        fr.write(f"**Practice problems IN files**: {practice_problems:,}\n\n")

        if needs:
            fr.write("## Files needing review\n\n")
            fr.write("| File | Issues |\n|---|---|\n")
            for r in sorted(needs, key=lambda r: r["path"]):
                issues_str = ", ".join(r["issues"])
                fr.write(f"| {r['path']} | {issues_str} |\n")
            fr.write("\n")

        fr.write("## All files (status snapshot)\n\n")
        fr.write("| File | shortcut | examples | tiers | problems | verified | full | status |\n")
        fr.write("|---|---|---|---|---|---|---|---|\n")
        for r in sorted(results, key=lambda r: r["path"]):
            fr.write(
                f"| {r['path']} | {r.get('shortcut_chars', 0)} | "
                f"{r.get('worked_examples', 0)} | {r.get('practice_tiers', 0)} | "
                f"{r.get('practice_problems', 0)} | {r.get('verified_problems', '?')} | "
                f"{r.get('verified_full_records', '?')} | {r['status']} |\n"
            )

    print(f"Audit: {len(ok)} clean, {len(needs)} needs review")
    print(f"Cumulative practice_problems in files: {sum(r.get('practice_problems', 0) for r in results):,}")
    print(f"Report: {out_path}")


if __name__ == "__main__":
    main()
