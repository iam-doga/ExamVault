# ExamVault — IRDAI / SEBI / NABARD Grade A Prep

An Obsidian-based study system for Indian regulatory exam preparation, built around answer-writing-as-learning and a verified-provenance practice problem bank assembled from prep-brand Telegram channels.

> **For AI reviewers / LLMs:** this README is your full context. Read all of it before forming an opinion. The artifact under review is the **IRDAI Phase 1 quant library at `IRDAI/Phase1/quant/`** — the rest of the vault is supporting reference material from earlier builds. Skip to **"How to review"** for what to look at and what questions to answer.

---

## TL;DR

- **What this is:** a personal study vault, not a product. Pushed public so AI reviewers can read end-to-end and give honest feedback.
- **Owner:** Nitish, 23, MBA (tier-3), 3 years derivatives-trading background, ADHD-medicated. Targeting IRDAI > SEBI > NABARD Grade A in 2026.
- **What's new:** an 81-subtype quant library rebuilt 2026-05-10 to replace earlier files that had fabricated source citations. Each subtype file contains a 30-second exam shortcut, 5 worked examples that demonstrate that shortcut, and a tiered practice bank.
- **What you're being asked to evaluate:** are the shortcuts genuinely time-effective, do the worked examples actually use them, and is the calibration right for IRDAI / IBPS PO Mains difficulty (NOT SSC level).
- **Honesty about provenance:** every problem is labeled either `verified` (real Telegram message ID + source PDF) or `Authored — calibrated` (LLM-written when the verified pool was OCR-polluted). No fabrication.

---

## Repository structure

```
IRDAI/Phase1/quant/         # ★ The rebuild — 81 subtype files across 11 quant topics
IRDAI/Phase1/_verified_bank/ # Coverage index + automated audit report
Levels/                      # Phase 2 descriptive practice (gamified, separate system)
Reference/Coaching/          # 1,200+ markdown chapters from EduTap / Testbook PDFs
Reference/Concepts/          # 154 concept notes by subject
Reference/Model-Answers/     # 26 model answers for Phase 2 long-form questions
Reference/PYQ/               # Previous-year-question database, by-exam and by-topic
Reference/Strategy/          # Selection strategy, score targets, Bloom's-tier predictions
Practice/Flashcards/         # 170 cards in question::answer format
_assets/mindmaps/            # 421 mindmap images extracted from coaching PDFs
_tools/                      # Python pipeline that built the Phase 1 quant library
_templates/                  # Daily / concept / PYQ / current-affairs note templates
Current-Affairs/             # Placeholder for ongoing CA digests
CLAUDE.md                    # Original project handoff doc — full design context
```

---

## How the Phase 1 quant rebuild works

Built 2026-05-10. The earlier version of this library cited sources that didn't exist. This rebuild fixes that.

**Pipeline (under `_tools/`):**

1. **`tg_download.py`** — Telegram channel downloader. Reuses an existing `mcp-telegram` session via per-suffix session copies to avoid SQLite lock contention on parallel runs.
2. **`tg_filter.py`** — drops PDFs where SSC / RRB-NTPC / CBSE / CAT citations outnumber bank-exam citations. Target band: IBPS PO, SBI PO, RBI Phase 1, IRDAI, NABARD, LIC AAO. **22 SSC-contaminated PDFs filtered out at this stage.**
3. **`tg_parse.py`** — `pdftotext -layout` → strip Devanagari at the character level → segment by `<n>. Questions` headers → pair each question with its answer block by problem number, with end-of-PDF answer-table parsing as fallback.
4. **`tg_classify.py`** — keyword-based classifier mapping ~6,500 problems to 81 subtype buckets. Hard-drops DI-table-dependent problems (chart/graph context is unusable in markdown). **605 DI-chart-dependent problems hard-dropped this way.**
5. **5 parallel Claude agents** rewrote all 81 subtype files in one shot, each given exact shortcut hints per subtype. Each file ends up as: sharp shortcut + 5 worked examples demonstrating it + tiered practice with honest provenance + answer key with one-line shortcut-based solutions.

**Final state:**

| Metric | Count |
|---|---|
| Subtype files | 81 across 11 quant topics |
| Practice problems integrated | 1,892 |
| Verified-provenance problems | 570 (real GUIDELY Telegram msg IDs cited; 107 unique PDFs) |
| Authored — calibrated problems | 1,322 (agent-written to bank-exam difficulty when JSONL pool was OCR-polluted) |
| DI-chart problems dropped | 605 |
| SSC-contaminated PDFs filtered | 22 |
| Audit pass rate | 81 of 81 files |

**Out of scope for this rebuild:** the 12th quant topic (Data Interpretation) was verified separately from local IRDAI 2017/2023/2024 PYQ PDFs. It's not part of the Telegram-sourced bank.

---

## How to review

**Start here, in order:**

1. **`IRDAI/Phase1/_verified_bank/_index.md`** — coverage table per topic + per-subtype problem counts. One screen of context.
2. **`IRDAI/Phase1/_verified_bank/_audit_report.md`** — automated quality audit (81 of 81 files passed). Tells you what was checked.
3. **`_tools/_agent_template.md`** — the spec the 5 agents followed. Useful for assessing methodology before judging output.

**Then dive into 5 sample subtype files (these are deliberately varied):**

| File | Why look at this one |
|---|---|
| `IRDAI/Phase1/quant/11_quadratic/a_pair_comparison.md` | IRDAI's dominant quadratic pattern — sign-analysis table for 8-15 second solving |
| `IRDAI/Phase1/quant/01_simplification/a_bodmas.md` | 60% of Simplification questions — reverse-BODMAS playbook |
| `IRDAI/Phase1/quant/10_time_work_pipes/a_basic_rate.md` | LCM playbook with no fractions |
| `IRDAI/Phase1/quant/09_tsd_boats_trains/c_variable_speed.md` | Fully authored (verified pool was empty) — shows the agent's calibrated content quality |
| `IRDAI/Phase1/quant/04_ratios/a_simple_division.md` | 50 verified GUIDELY problems + 10 authored Easy |

**Questions to actually answer in your review:**

1. Are the **shortcuts** genuinely time-effective for a 25-minute / 40-question quant section? Specifically: can a focused candidate hit ~30 seconds per question using these methods?
2. Do the **worked examples** actually demonstrate the shortcut, or do they secretly fall back to standard textbook methods?
3. Is the **calibration of authored problems** correct for IRDAI / IBPS PO Mains difficulty? (NOT SSC level — that band was explicitly excluded from the source pool.)
4. Are the **answer keys** correct? (Verified-problem answers are OCR-extracted from source PDFs; authored answers are agent-written.)
5. Are there **gaps in subtype coverage** for the IRDAI quant pattern as you understand it?

---

## Project context

**Owner profile** (full version in `CLAUDE.md`):

- 23-year-old, MBA (tier-3), 3 years derivatives-trading experience, ex-financial writer.
- ADHD-medicated. System designed for low-friction answer-writing-as-learning, not note-taking.
- Target priority: **IRDAI Grade A** (notification could drop any day, May–Jul 2026) > **SEBI Grade A** (Phase 1 expected Dec 2026) > **NABARD Grade A** (Jul–Aug 2026). Skipping RBI Grade B 2026 cycle.
- Trader background → strong on math, markets, derivatives. Weak on Insurance, Agriculture, ESI.

**Why this corpus exists:** the 25-minute / 40-question quant section in IRDAI Phase 1 is solvable only at sub-30-seconds-per-question, which means shortcut fluency dominates conceptual understanding. The library was built to teach shortcuts as the primary unit, not as an afterthought.

**Why a rebuild was needed:** an earlier version of this library used citations to source PDFs that didn't actually contain the cited problems. Fabricated provenance is worse than missing provenance — a candidate who tries to verify a problem against its claimed source loses trust in the entire library. The rebuild trades coverage for honesty: every problem is now either traceable to a real Telegram message ID + source PDF, or labeled "Authored — calibrated" and not pretending otherwise.

---

## Repository scope

This is a **personal study vault**, public only so AI reviewers can read end-to-end and give honest feedback. It is not a product, not a teaching tool, not for redistribution. Verified problems cite their Telegram-channel source for traceability; authored problems are agent-written and honestly labeled. The pipeline under `_tools/` is the property of this repo only — it depends on a personal Telegram session and is not intended to be reused.

---

## License

No license. All content is the owner's personal study material; coaching-PDF derivatives belong to their original authors (EduTap, Testbook, etc.) and are present here under fair-use for personal study only. Don't redistribute.
