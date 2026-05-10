---
type: workflow
purpose: How to get Claude to grade your level answers
---

# Grading Workflow

You wrote an answer in `[!my-answer]`. You want Claude to grade it. Here's how.

---

## The two-line workflow

1. Write your answer inside the `[!my-answer]` callout of any level. Just type after `> ` like normal markdown.
2. In Claude Code (this terminal), say: **"grade Level X"** (or "grade the level I'm on", or paste the level filename).

Claude will:
- Read the level file's `[!challenge]`, `[!my-answer]`, `[!tip]` (model answer), and the score-yourself checklist
- Compare your answer to the model: facts present, structure, current-2026 data anchors, exam traps avoided, length appropriate to marks
- Append a `[!grader]` callout to the file with:
  - **Score (0-5)** matching what the slider would award you
  - **What you nailed** — points you got right with credit
  - **What you missed** — gaps from the checklist
  - **Structural notes** — was it numbered? did it have intro/conclusion?
  - **One-line fix** to push the answer up a band

After grading, you can update the `score` slider in the level to match Claude's score (or use your own self-assessment — Claude's grade is advisory, your judgement wins).

---

## What Claude is checking against

For descriptive answers (Paper II long, Paper III medium):
- Did you cite the **specific data point** the question demands (e.g., "3.7%", "Act No. 40 of 2025", "20 December 2025 assent")?
- Did you avoid the **named trap** in the briefing (e.g., "Amendment Act NOT yet commenced", "composite licensing OMITTED")?
- Did you **structure**? (numbered points, sub-headings, intro + conclusion for 24-mark)
- Did you stay within the **mark/word budget**? (24 marks ≈ 300-350 words; 15 marks ≈ 200; 5 marks ≈ 80)
- Did you bring in **one cross-reference** (linking macro / regulation / current affairs)?

For MCQ sets (SEBI/NABARD/RBI mocks):
- How many attempted vs total?
- Accuracy on attempted = (correct - 0.25 × wrong) / attempted?
- Net score = correct - 0.25 × wrong?
- Did you stay under 60-65% attempt rate (the `30-40-30` rule)?

For case studies:
- Did you identify the **principle / framework** in play (e.g., proximate cause, Kotter, BATNA)?
- Did you **apply** it to the specific facts given?
- Did you **conclude** with a recommendation?

---

## Sample grade output

Claude will write something like this back into the file:

```
> [!grader] Grade — 4/5 · Level 15
> **Nailed:** Act No. 40, 20 Dec 2025 assent, FDI 100% conditions, FRB capital reduction, perpetual registration. Solid 5-point structure.
> **Missed:** Composite licensing omission (the headline trap). No quantification of expected FDI inflow (USD 5-7 bn). No cross-link to Bima Trinity.
> **Structure:** Good — numbered, intro present. Conclusion was a one-liner; needs a forward-looking statement.
> **Push to 5:** Add the composite-licensing OMISSION line + USD 5-7 bn FDI estimate + "the Act is the legal scaffolding for Insurance Vision 2047" as the closing thesis.
```

That stays in the file forever — it's your audit trail across the 135 levels.

---

## What if Obsidian and Claude Code aren't both open?

You don't need them both open. Claude reads the file directly. The flow:
1. Write in Obsidian → save (Ctrl+S, though Obsidian auto-saves)
2. Switch to Claude Code → "grade Level X"
3. Claude appends grader callout to the file
4. Switch back to Obsidian → see the green grader feedback box at the bottom of the level

---

## What if you want a fresh re-grade?

Just delete the existing `[!grader]` callout (or leave both — Claude will append a new one with a date). Ask "re-grade Level X" and Claude will treat it as a new attempt.

---

## What Claude won't do

- Won't pretend you scored higher than the answer warrants. The whole point is honest signal.
- Won't dock you for things outside the question's mark budget (a 5-mark short note doesn't need 350 words).
- Won't critique your handwriting or English style — only content + structure.
- Won't auto-update the `score:` frontmatter — you choose the slider value yourself based on the grade.
