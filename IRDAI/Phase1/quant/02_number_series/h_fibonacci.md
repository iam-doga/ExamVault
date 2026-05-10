---
topic: Number Series
subtype: fibonacci
priority: medium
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

# Fibonacci-Type Series

> **Parent:** [[../_index|Number Series]] | **Time target:** ~25 sec/problem
> **Frequency:** ~5% of all series Qs in IBPS PO + SBI PO + IRDAI Phase 1
> **Difficulty:** Easy → Moderate → Hard

## Status checklist
- [ ] Concept read
- [ ] 5 worked examples solved
- [ ] Easy tier — Score: __ / 4
- [ ] Moderate tier — Score: __ / 6
- [ ] Hard tier — Score: __ / 4
- [ ] **Subtype mastered** (≥85% accuracy in target time)

## The shortcut

**Each term = sum of previous two.** Variants: term = product of previous two, term = (a+b)/2 (average), Tribonacci (sum of 3). Fibonacci sequence: 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89. The instant tell is when t(n) ≈ t(n-1) + t(n-2) — verify with two consecutive checks.

**Pattern recognition:** terms grow like t(n) ≈ 1.618·t(n-1) (golden ratio). Or seemingly chaotic sequence where consecutive sums work out.

**Reflexes — Fibonacci variants:**
- Standard Fibonacci: t(n) = t(n-1) + t(n-2)
- Lucas-type: starts 2, 1 instead of 1, 1
- Tribonacci: t(n) = t(n-1) + t(n-2) + t(n-3)
- Multiplicative-Fib: t(n) = t(n-1) × t(n-2)
- Average-Fib: t(n) = (t(n-1) + t(n-2))/2

**Speed protocol:**
1. Compute t(3) − t(2) − t(1). If 0 → standard Fibonacci.
2. If t(3) = t(1) × t(2) → multiplicative-Fib.
3. If t(3) = (t(1)+t(2))/2 → averaging.
4. If t(4) = t(1)+t(2)+t(3) → Tribonacci.

## Worked examples (5)

> [!example] Example 1 (Easy)
> 1, 1, 2, 3, 5, 8, ?
>
> Standard Fibonacci. 5+8 = **13**.

> [!example] Example 2 (Easy-Moderate)
> 2, 1, 3, 4, 7, 11, ?
>
> Lucas-type (start 2, 1). 7+11 = **18**.

> [!example] Example 3 (Moderate)
> 3, 5, 8, 13, 21, ?
>
> Each = sum of previous two. 13+21 = **34**.

> [!example] Example 4 (Moderate-Hard)
> 1, 2, 3, 6, 11, 20, ?
>
> Tribonacci-shape: 6 = 1+2+3, 11 = 2+3+6, 20 = 3+6+11. Next = 6+11+20 = **37**.

> [!example] Example 5 (Hard)
> 2, 3, 6, 18, 108, ?
>
> Multiplicative: each = product of previous two. 18×108 = **1944**.

## Authored practice — Easy tier (4)

> [!practice]- Click to expand — Prelims-level
> 1. 1, 1, 2, 3, 5, 8, ?  
>     (a) 11  (b) 13  (c) 14  (d) 16  (e) 21  *(Authored — calibrated to fibonacci)*
>
> 2. 2, 1, 3, 4, 7, 11, ?  
>     (a) 14  (b) 16  (c) 18  (d) 19  (e) 22  *(Authored — calibrated to fibonacci)*
>
> 3. 5, 7, 12, 19, 31, ?  
>     (a) 47  (b) 49  (c) 50  (d) 52  (e) 54  *(Authored — calibrated to fibonacci)*
>
> 4. 1, 4, 5, 9, 14, ?  
>     (a) 21  (b) 22  (c) 23  (d) 24  (e) 25  *(Authored — calibrated to fibonacci)*

## Authored practice — Moderate tier (6)

> [!practice]- Click to expand — Topic-Wise / Mid-difficulty
> 5. 3, 5, 8, 13, 21, ?  
>     (a) 30  (b) 32  (c) 34  (d) 36  (e) 38  *(Authored — calibrated to fibonacci)*
>
> 6. 8, 13, 21, 34, 55, ?  
>     (a) 79  (b) 82  (c) 85  (d) 89  (e) 92  *(Authored — calibrated to fibonacci)*
>
> 7. 2, 3, 5, 8, 13, 21, ?  
>     (a) 28  (b) 30  (c) 32  (d) 34  (e) 36  *(Authored — calibrated to fibonacci)*
>
> 8. 4, 7, 11, 18, 29, ?  
>     (a) 44  (b) 45  (c) 46  (d) 47  (e) 48  *(Authored — calibrated to fibonacci)*
>
> 9. 1, 2, 3, 6, 11, 20, ?  
>     (a) 33  (b) 35  (c) 37  (d) 39  (e) 41  *(Authored — calibrated to fibonacci)*
>
> 10. 6, 9, 15, 24, 39, ?  
>     (a) 60  (b) 63  (c) 66  (d) 69  (e) 72  *(Authored — calibrated to fibonacci)*

## Authored practice — Hard tier (4)

> [!practice]- Click to expand — Mains-level (over-train)
> 11. 2, 3, 6, 18, 108, ?  
>     (a) 1620  (b) 1840  (c) 1944  (d) 2080  (e) 2160  *(Authored — calibrated to fibonacci)*
>
> 12. 1, 1, 2, 4, 7, 13, 24, ?  
>     (a) 36  (b) 40  (c) 44  (d) 48  (e) 52  *(Authored — calibrated to fibonacci)*
>
> 13. 0, 1, 1, 2, 4, 7, 13, ?  
>     (a) 22  (b) 24  (c) 26  (d) 28  (e) 30  *(Authored — calibrated to fibonacci)*

> 14. 5, 8, 13, 21, 34, 55, ?  
>     (a) 78  (b) 82  (c) 85  (d) 89  (e) 92  *(Authored — calibrated to fibonacci)*

## Answer key

> [!success]- Click to reveal
> 1. **B** — 5+8 = 13
> 2. **C** — 7+11 = 18
> 3. **C** — sum of prev 2: 19+31 = 50
> 4. **C** — sum of prev 2: 9+14 = 23
> 5. **C** — 13+21 = 34
> 6. **D** — 34+55 = 89
> 7. **D** — 13+21 = 34
> 8. **D** — 18+29 = 47
> 9. **C** — Tribonacci: 6+11+20 = 37
> 10. **B** — 24+39 = 63
> 11. **C** — Multiplicative: 18×108 = 1944
> 12. **C** — Tribonacci: 7+13+24 = 44
> 13. **B** — Tribonacci: 4+7+13 = 24
> 14. **D** — 34+55 = 89

## Common traps

1. **Mixing Fibonacci with AP/GP.** First few Fibonacci terms (1,1,2,3) look almost arithmetic. Always verify 3+ pairs.
2. **Missing the variant.** 1, 2, 3, 6 isn't standard Fib (1+2=3 ✓ but 2+3=5, not 6). Could be Tribonacci.
3. **Multiplicative-Fib at start.** Series like 2, 3, 6, 18 — verify 2×3=6, 3×6=18 — indicates ×Fib not +Fib.
4. **Rapid-growth flag.** If terms grow ~1.6× per step → standard Fib. If they grow much faster → multiplicative.
5. **Lucas vs Fibonacci.** Lucas starts (2,1) and shares the +rule. Both give similar growth.

## Verified sources

- Authored — calibrated for fibonacci (questions 1-14)

> **Note:** No verified GUIDELY pool for this subtype. All problems authored at IRDAI/IBPS PO calibration using standard Fib, Lucas, Tribonacci, and multiplicative-Fib variants common in 2022-2025 papers.
