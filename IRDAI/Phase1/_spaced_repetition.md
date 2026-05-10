# Spaced Repetition Queue

> **The mechanic:** When you get a problem wrong OR solve it slow (>2× time target), flag it here. Resurface at SM-2-style intervals: 1d → 3d → 7d → 14d → 30d.
>
> **The why:** Procedural skill needs spaced retrieval, not massed cramming. Research-backed (Anki SM-2, FSRS algorithm, Ericsson deliberate practice).
>
> **The rule:** Clear the "due today" queue at the end of each weekend session. Don't let it pile.

## How to flag a problem

When you encounter a problem in any subtype file that:
- You **got wrong** → flag with `Wrong`
- You **solved correctly but slow** (>2× target time) → flag with `Slow`
- You **had to look up the shortcut** mid-solve → flag with `Concept-gap`

Add an entry below in this format:

```
- [ ] [[quant/03_percentages/c_population#problem-23|Pop-23]] | Wrong | First seen 2026-05-15 | Next 2026-05-16 | Stage 1
```

When stage advances on successful re-solve:
- Stage 1 (1 day later)
- Stage 2 (3 days)
- Stage 3 (7 days)
- Stage 4 (14 days)
- Stage 5 (30 days) → graduated, remove from queue

If you fail re-solve at any stage → reset to Stage 1.

## Active queue

### Due today

_None yet — flag problems as you encounter them._

### Due this week

_None._

### Due later (Stage 4-5)

_None._

## Graduated (mastered)

| Problem | Days to graduate | Final stage |
|---|---|---|

## Statistics

- **Total problems flagged:** 0
- **Currently in queue:** 0
- **Graduated:** 0
- **Average days to graduation:** —
- **Reset rate (failed re-solves):** —

## Weekend protocol

Every Saturday/Sunday session, work this queue first (15-30 min):
1. Sort by due date
2. Re-attempt every problem due today
3. Mark stage advance / reset
4. Clear graduated entries to the bottom table

→ Back to [[_index|Master Dashboard]]
