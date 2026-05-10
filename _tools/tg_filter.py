#!/usr/bin/env python3
"""
Source-level filter: scan staged PDFs, classify by exam-citation profile,
and write keep/drop lists.

Target exam family (KEEP): IBPS PO/Clerk, SBI PO/Clerk, RBI Phase 1/Grade B,
IRDAI, NABARD, LIC AAO. These share the same officer-level difficulty band.

Drop: SSC (all variants — CHSL/CGL/MTS/CPO), RRB NTPC, school/CBSE/ICSE,
CAT/MAT, anything else outside the bank-exam family.

Decision rule per PDF:
    drop_count >  keep_count          -> DROP   (predominantly off-target)
    keep_count >= 1 and drop_count==0 -> KEEP   (pure)
    keep_count >= drop_count          -> KEEP   (mixed but bank-led)
    no citations at all               -> KEEP   (Topic-Wise Bundle is bank-default)
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path

KEEP_PATTERNS = re.compile(
    r"\b(?:IBPS\s*(?:PO|Clerk|RRB|SO)|SBI\s*(?:PO|Clerk|SO)|RBI\s*(?:Grade\s*[AB]|Phase\s*[12]|Assistant)|IRDAI|NABARD|LIC\s*(?:AAO|ADO|Assistant)|FCI|NIACL|UIIC|GIC)\b",
    re.IGNORECASE,
)
DROP_PATTERNS = re.compile(
    r"\b(?:SSC\s*(?:CHSL|CGL|MTS|CPO|GD|JE|Stenographer)?|RRB\s*(?:NTPC|Group\s*D|JE|ALP|Tech)|CBSE|ICSE|Class\s*\d+|CAT\s*20\d{2}|MAT\s*20\d{2}|XAT|SNAP|UPSC\s*(?:CSE|CDS|NDA))\b",
    re.IGNORECASE,
)


def pdftotext_safe(pdf: Path, max_pages: int = 5) -> str:
    """Read up to first N pages of the PDF as plain text."""
    try:
        r = subprocess.run(
            ["pdftotext", "-l", str(max_pages), "-q", str(pdf), "-"],
            check=True, capture_output=True, text=True, timeout=30,
        )
        return r.stdout
    except subprocess.SubprocessError as exc:
        return f"<<ERR {exc}>>"


def scan_pdf(pdf: Path) -> dict:
    text = pdftotext_safe(pdf)
    keep_hits = KEEP_PATTERNS.findall(text)
    drop_hits = DROP_PATTERNS.findall(text)
    decision = "drop" if len(drop_hits) > len(keep_hits) else "keep"
    return {
        "pdf": pdf.name,
        "size_kb": pdf.stat().st_size // 1024,
        "keep_hits": len(keep_hits),
        "drop_hits": len(drop_hits),
        "keep_samples": list(set([h.upper() for h in keep_hits]))[:5],
        "drop_samples": list(set([h.upper() for h in drop_hits]))[:5],
        "decision": decision,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--staging", required=True, help="Root staging dir (will scan all *.pdf recursively)")
    ap.add_argument("--out", required=True, help="Output JSON path with keep/drop classification")
    ap.add_argument("--apply", action="store_true",
                    help="If set, MOVE drop-classified PDFs to a sibling _dropped/ folder")
    args = ap.parse_args()

    staging = Path(args.staging).expanduser().resolve()
    out_path = Path(args.out).expanduser().resolve()

    pdfs = [p for p in sorted(staging.rglob("*.pdf"))
            if "_dropped" not in p.parts]
    if not pdfs:
        raise SystemExit(f"No PDFs under {staging}")

    pdf_path_lookup: dict[str, Path] = {p.name: p for p in pdfs}
    print(f"Scanning {len(pdfs)} PDFs...")
    results = [scan_pdf(p) for p in pdfs]
    keep = [r for r in results if r["decision"] == "keep"]
    drop = [r for r in results if r["decision"] == "drop"]

    out = {
        "staging": str(staging),
        "total_pdfs": len(pdfs),
        "keep_count": len(keep),
        "drop_count": len(drop),
        "keep": keep,
        "drop": drop,
    }
    out_path.write_text(json.dumps(out, indent=2, ensure_ascii=False))
    print(f"KEEP: {len(keep)} | DROP: {len(drop)}")
    print(f"Wrote: {out_path}")

    if drop:
        print("\nDROPPED (top 15):")
        for r in drop[:15]:
            print(f"  drop_hits={r['drop_hits']} keep_hits={r['keep_hits']}  {r['pdf'][:75]}")
            print(f"    drops={r['drop_samples']}")

    if args.apply and drop:
        moved = 0
        for r in drop:
            src = pdf_path_lookup.get(r["pdf"])
            if src is None or not src.exists():
                continue
            dropped_dir = src.parent / "_dropped"
            dropped_dir.mkdir(exist_ok=True)
            target = dropped_dir / src.name
            src.rename(target)
            moved += 1
        print(f"Moved {moved} PDFs to _dropped/ subdirs")


if __name__ == "__main__":
    main()
