# ExamVault — IRDAI / SEBI / NABARD Grade A Prep

An Obsidian-based study system for Indian regulatory exam preparation. Built around answer-writing practice (the user's primary learning method), with verified-provenance practice problem banks pulled from prep-brand Telegram channels.

## Quick orientation for reviewers

**The corpus you're being asked to review:** the **IRDAI Phase 1 quant library** at `IRDAI/Phase1/quant/` — 81 subtype files across 11 quant topics, each with a 30-second exam shortcut, 5 worked examples demonstrating the shortcut, and a tiered practice bank.

**Other content in the vault** (built before the latest rebuild):
- `Levels/` — gamified Phase 2 descriptive practice (different system)
- `Reference/Coaching/` — 1,200+ markdown chapters converted from EduTap / Testbook coaching PDFs
- `Reference/` — model answers, strategy notes, PYQ database, exam predictions
- `_assets/mindmaps/` — 421 mindmap images extracted from coaching PDFs
- `Practice/Flashcards/` — 170 flashcards in `question::answer` format
- `Current-Affairs/` — placeholder for ongoing CA digests

## What was built in the latest rebuild (2026-05-10)

A verified-provenance practice library replacing earlier fabricated source attributions.

**Pipeline:**
1. `_tools/tg_download.py` — Telegram channel downloader, reuses an existing mcp-telegram session via per-suffix session copies (avoids SQLite lock contention on parallel runs)
2. `_tools/tg_filter.py` — drops PDFs where SSC/RRB-NTPC/CBSE/CAT citations outnumber bank-exam citations (target band: IBPS PO / SBI PO / RBI Phase 1 / IRDAI / NABARD / LIC AAO)
3. `_tools/tg_parse.py` — `pdftotext -layout` → strips Devanagari at character level → segments by `<n>. Questions` headers → pairs question with answer block by problem number, with end-of-PDF answer-table parsing as fallback
4. `_tools/tg_classify.py` — keyword-based classifier mapping ~6,500 problems to 81 subtype buckets, with hard-drop for DI-table-dependent problems (chart/graph context unusable in markdown)
5. **5 parallel Claude agents** (each given exact shortcut hints per subtype) rewrote all 81 files: sharp shortcut + 5 worked examples demonstrating it + tiered practice with honest provenance + answer key with one-line shortcut-based solutions

**Final state:**
- 1,892 practice problems integrated across 81 files
- 570 verified-provenance (real GUIDELY Telegram msg IDs cited; 107 unique PDFs)
- 1,322 authored-calibrated (agent-written to bank-exam difficulty, honest "Authored — calibrated" label — used when JSONL pool was OCR-polluted)
- 605 DI-chart-dependent problems hard-dropped (correctly — unusable without visual)
- 22 SSC-contaminated PDFs filtered at source
- DI subtype (12 of 12 quant topics) **not part of this rebuild** — separately verified earlier from local IRDAI 2017/2023/2024 PYQ PDFs

## What to look at first

1. `IRDAI/Phase1/_verified_bank/_index.md` — coverage table per topic + per-subtype problem counts
2. `IRDAI/Phase1/_verified_bank/_audit_report.md` — automated quality audit (81 of 81 files passed)
3. **Sample subtype files** to assess teaching quality:
   - `IRDAI/Phase1/quant/11_quadratic/a_pair_comparison.md` — IRDAI's dominant quadratic pattern; sign-analysis table for 8-15 second solving
   - `IRDAI/Phase1/quant/01_simplification/a_bodmas.md` — 60% of Simplification questions; reverse-BODMAS playbook
   - `IRDAI/Phase1/quant/10_time_work_pipes/a_basic_rate.md` — LCM playbook with no fractions
   - `IRDAI/Phase1/quant/09_tsd_boats_trains/c_variable_speed.md` — fully authored (empty pool); shows the agent's calibrated content quality
   - `IRDAI/Phase1/quant/04_ratios/a_simple_division.md` — 50 verified GUIDELY problems + 10 authored Easy
4. `_tools/_agent_template.md` — the spec the 5 agents followed (useful to assess methodology)

## Reviewer questions to consider

- Are the **shortcuts** genuinely time-effective for a 25-minute / 40-question quant section? Specifically, can a focused candidate hit 30 seconds per question using these methods?
- Do the **worked examples** actually demonstrate the shortcut, or do they secretly fall back to standard methods?
- Is the **calibration of authored problems** correct for IRDAI / IBPS PO Mains difficulty? (NOT SSC level — that was explicitly excluded)
- Are the **answer keys** correct? (Answer keys for verified problems were OCR-extracted from source PDFs; authored answer keys were agent-written)
- Are there **gaps in subtype coverage** for the IRDAI exam pattern as you understand it?

## Project context

User profile (from `CLAUDE.md`):
- 23-year-old, MBA, 3 years derivatives trading experience
- ADHD-medicated; system designed for low-friction answer-writing-as-learning
- Target exam priority: IRDAI Grade A > SEBI Grade A (General) > NABARD Grade A > RBI Grade B (skipping 2026 cycle)
- Trader background → strong on math/markets/derivatives, weak on Insurance / Agriculture / ESI

## Repository scope

This is a **personal study vault** — pushed private so reviewers can offer opinions. NOT a production tool, NOT for redistribution. Verified problems cite their Telegram-channel source for traceability; authored problems are agent-written and honestly labeled.
