---
topic: Number Series
subtype: square_based
priority: high
status: not_started
last_session: 
total_attempted: 0
correct_count: 0
avg_time_seconds: 25
created: 2026-05-10
verified: 2026-05-10
verified_problems: 0
verified_full_records: 0
verified_sources: Authored — calibrated
---

# Square-Based Series

> **Parent:** [[../_index|Number Series]] | **Time target:** ~25 sec/problem
> **Frequency:** ~10% of all series Qs in IBPS PO + SBI PO + IRDAI Phase 1
> **Difficulty:** Easy → Moderate → Hard

## Status checklist
- [ ] Concept read
- [ ] 5 worked examples solved
- [ ] Easy tier — Score: __ / 4
- [ ] Moderate tier — Score: __ / 6
- [ ] Hard tier — Score: __ / 4
- [ ] **Subtype mastered** (≥85% accuracy in target time)

## The shortcut

**Recognize squares cold: 1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225.** Common patterns: n², n²±constant, (n+1)², n(n+1). When you see numbers near these (e.g., 122, 145, 197), suspect square-based with a constant offset.

**Pattern recognition:** terms that look "almost square" (3, 8, 15, 24, 35 → n²-1). Or perfect-square exact sequences (1, 4, 9, 16). Or term differences forming squares (1, 4, 9, 16, 25 as gaps).

**Reflexes — square families:**
- n² (1, 4, 9, 16, 25, 36, …)
- n²+1 (2, 5, 10, 17, 26, 37, …)
- n²−1 (0, 3, 8, 15, 24, 35, …)
- n(n+1) (2, 6, 12, 20, 30, 42, …)
- 2n²+1 (3, 9, 19, 33, 51, 73, …)

**Speed protocol:**
1. Are terms ≈ 1, 4, 9, 16…? Then n²-family.
2. Compute differences. If differences are ODD numbers (1, 3, 5, 7, 9), suspect squares (since n² − (n-1)² = 2n−1).
3. Check t(n) − n² for constant → that's the offset.

## Worked examples (5)

> [!example] Example 1 (Easy)
> 1, 4, 9, 16, 25, ?
>
> Pure squares: 1², 2², 3², 4², 5². Next = 6² = **36**.

> [!example] Example 2 (Easy-Moderate)
> 2, 5, 10, 17, 26, ?
>
> Each term = n²+1 (1+1, 4+1, 9+1, 16+1, 25+1). Next = 36+1 = **37**.

> [!example] Example 3 (Moderate)
> 0, 3, 8, 15, 24, ?
>
> n²−1 family: 1−1, 4−1, 9−1, 16−1, 25−1. Next = 36−1 = **35**.

> [!example] Example 4 (Moderate-Hard)
> 2, 6, 12, 20, 30, ?
>
> n(n+1) family: 1·2, 2·3, 3·4, 4·5, 5·6. Next = 6·7 = **42**.

> [!example] Example 5 (Hard)
> 3, 12, 27, 48, 75, ?
>
> Each = 3·n²: 3·1, 3·4, 3·9, 3·16, 3·25. Next = 3·36 = **108**.

## Authored practice — Easy tier (4)

> [!practice]- Click to expand — Prelims-level
> 1. 1, 4, 9, 16, 25, ?  
>     (a) 30  (b) 33  (c) 36  (d) 39  (e) 42  *(Authored — calibrated to square_based)*
>
> 2. 4, 9, 16, 25, 36, ?  
>     (a) 45  (b) 48  (c) 49  (d) 51  (e) 54  *(Authored — calibrated to square_based)*
>
> 3. 121, 100, 81, 64, 49, ?  
>     (a) 30  (b) 32  (c) 36  (d) 38  (e) 40  *(Authored — calibrated to square_based)*
>
> 4. 2, 5, 10, 17, 26, ?  
>     (a) 33  (b) 35  (c) 37  (d) 39  (e) 41  *(Authored — calibrated to square_based)*

## Authored practice — Moderate tier (6)

> [!practice]- Click to expand — Topic-Wise / Mid-difficulty
> 5. 0, 3, 8, 15, 24, ?  
>     (a) 33  (b) 35  (c) 37  (d) 39  (e) 41  *(Authored — calibrated to square_based)*
>
> 6. 2, 6, 12, 20, 30, ?  
>     (a) 38  (b) 40  (c) 42  (d) 44  (e) 46  *(Authored — calibrated to square_based)*
>
> 7. 5, 11, 19, 29, 41, ?  
>     (a) 51  (b) 53  (c) 55  (d) 57  (e) 59  *(Authored — calibrated to square_based)*
>
> 8. 1, 8, 27, 64, 125, ?  
>     (a) 196  (b) 216  (c) 225  (d) 243  (e) 256  *(Authored — calibrated to square_based)*
>
> 9. 4, 16, 36, 64, 100, ?  
>     (a) 121  (b) 144  (c) 169  (d) 196  (e) 225  *(Authored — calibrated to square_based)*
>
> 10. 6, 14, 28, 48, 74, ?  
>     (a) 96  (b) 100  (c) 104  (d) 106  (e) 110  *(Authored — calibrated to square_based)*

## Authored practice — Hard tier (4)

> [!practice]- Click to expand — Mains-level (over-train)
> 11. 3, 12, 27, 48, 75, ?  
>     (a) 96  (b) 102  (c) 108  (d) 114  (e) 120  *(Authored — calibrated to square_based)*
>
> 12. 8, 27, 64, 125, 216, ?  
>     (a) 289  (b) 324  (c) 343  (d) 361  (e) 400  *(Authored — calibrated to square_based)*
>
> 13. 5, 12, 23, 38, 57, ?  
>     (a) 78  (b) 80  (c) 82  (d) 84  (e) 86  *(Authored — calibrated to square_based)*
>
> 14. 7, 23, 47, 79, 119, ?  
>     (a) 159  (b) 163  (c) 167  (d) 171  (e) 175  *(Authored — calibrated to square_based)*

## Answer key

> [!success]- Click to reveal
> 1. **C** — n² → 36
> 2. **C** — squares 2²-6² → 49
> 3. **C** — descending squares → 36
> 4. **C** — n²+1 → 37
> 5. **B** — n²−1 → 35
> 6. **C** — n(n+1) → 6·7 = 42
> 7. **C** — gaps 6,8,10,12 (AP) → 41+14 = 55; or 2n²+3 family
> 8. **B** — cubes (overlap with cube-based; 6³=216)
> 9. **B** — (2n)²: 2,4,6,8,10 → next 12² = 144
> 10. **C** — gaps 8,14,20,26 (AP d=6) → 74+30 = 104
> 11. **C** — 3·n² → 3·36 = 108
> 12. **C** — n³ (overlap) → 7³ = 343
> 13. **B** — gaps 7,11,15,19 (AP d=4) → 57+23 = 80
> 14. **C** — gaps 16,24,32,40 (AP d=8) → 119+48 = 167

## Common traps

1. **Off-by-one square index.** 4 = 2², 9 = 3². Don't confuse term-position with square root.
2. **Constant-offset masking.** A series like 5, 8, 13, 20, 29 has gaps 3,5,7,9 (odd numbers — AP) — that's a SQUARE+constant: 4+1, 9-1, 16-3 — verify by checking term−n².
3. **Square vs cube confusion.** 1,8,27,64 are cubes; 1,4,9,16 are squares. Always check second term: 4=square, 8=cube.
4. **Pythagorean triples decoy.** 9, 16, 25 looks like 3²,4²,5² — but if it's 3-4-5 triple, the next isn't 36; it's a different family.
5. **n(n+1) drift.** 2,6,12,20 are products n(n+1), not pure squares. Verify by computing n² and seeing if offset is n.

## Verified sources

- Authored — calibrated for square_based (questions 1-14)

> **Note:** No verified GUIDELY pool for this subtype. All problems authored at IRDAI/IBPS PO calibration using n², n²±k, n(n+1), and 2n²+c patterns common in 2022-2025 papers.
