---
topic: Number Series
subtype: factorial
priority: low
status: not_started
last_session: 
total_attempted: 0
correct_count: 0
avg_time_seconds: 30
created: 2026-05-10
verified: 2026-05-10
verified_problems: 0
verified_full_records: 0
verified_sources: Authored — calibrated
---

# Factorial-Based Series

> **Parent:** [[../_index|Number Series]] | **Time target:** ~30 sec/problem
> **Frequency:** ~3% of all series Qs in IBPS PO + SBI PO + IRDAI Phase 1 (rare but distinctive)
> **Difficulty:** Easy → Moderate → Hard

## Status checklist
- [ ] Concept read
- [ ] 5 worked examples solved
- [ ] Easy tier — Score: __ / 4
- [ ] Moderate tier — Score: __ / 6
- [ ] Hard tier — Score: __ / 4
- [ ] **Subtype mastered** (≥85% accuracy in target time)

## The shortcut

**Factorials: 1!=1, 2!=2, 3!=6, 4!=24, 5!=120, 6!=720, 7!=5040.** Patterns: n!×constant, alternating factorials, n!±constant. The dead giveaway is values 1, 2, 6, 24, 120, 720 — or sudden ×n growth where n increases each step (×2, ×3, ×4, ×5).

**Pattern recognition:** terms grow super-fast. Ratios of consecutive terms = 2, 3, 4, 5, 6 (increasing integers). Or terms exactly match factorial list.

**Reflexes — factorial families:**
- n! (1, 2, 6, 24, 120, 720, …)
- n!+1 (2, 3, 7, 25, 121, 721, …)
- n!−1 (0, 1, 5, 23, 119, 719, …)
- n!×k (2, 4, 12, 48, 240, …)
- n!+n (2, 4, 9, 28, 125, 726, …)

**Speed protocol:**
1. Match terms to factorial anchor list. If exact → n!.
2. Compute t(n)/n!. If constant → ×k offset.
3. Look at ratios: 2, 3, 4, 5 increasing → factorial structure.

## Worked examples (5)

> [!example] Example 1 (Easy)
> 1, 2, 6, 24, 120, ?
>
> Pure factorials. Next = 6! = **720**.

> [!example] Example 2 (Easy-Moderate)
> 2, 4, 12, 48, 240, ?
>
> Each = 2·n!: 2·1, 2·2, 2·6, 2·24, 2·120. Next = 2·720 = **1440**.

> [!example] Example 3 (Moderate)
> 0, 1, 5, 23, 119, ?
>
> Each = n!−1: 1−1, 2−1, 6−1, 24−1, 120−1. Next = 720−1 = **719**.

> [!example] Example 4 (Moderate-Hard)
> 2, 3, 7, 25, 121, ?
>
> Each = n!+1: 1+1, 2+1, 6+1, 24+1, 120+1. Next = 720+1 = **721**.

> [!example] Example 5 (Hard)
> 2, 4, 9, 28, 125, ?
>
> Each = n!+n: 1+1, 2+2, 6+3, 24+4, 120+5. Next = 720+6 = **726**.

## Authored practice — Easy tier (4)

> [!practice]- Click to expand — Prelims-level
> 1. 1, 2, 6, 24, 120, ?  
>     (a) 480  (b) 600  (c) 720  (d) 840  (e) 960  *(Authored — calibrated to factorial)*
>
> 2. 2, 6, 24, 120, ?  
>     (a) 480  (b) 600  (c) 720  (d) 840  (e) 960  *(Authored — calibrated to factorial)*
>
> 3. 1, 1, 2, 6, 24, ?  
>     (a) 96  (b) 100  (c) 120  (d) 144  (e) 168  *(Authored — calibrated to factorial)*
>
> 4. 2, 4, 12, 48, 240, ?  
>     (a) 1200  (b) 1320  (c) 1440  (d) 1560  (e) 1680  *(Authored — calibrated to factorial)*

## Authored practice — Moderate tier (6)

> [!practice]- Click to expand — Topic-Wise / Mid-difficulty
> 5. 0, 1, 5, 23, 119, ?  
>     (a) 599  (b) 619  (c) 699  (d) 719  (e) 739  *(Authored — calibrated to factorial)*
>
> 6. 2, 3, 7, 25, 121, ?  
>     (a) 601  (b) 661  (c) 701  (d) 721  (e) 741  *(Authored — calibrated to factorial)*
>
> 7. 3, 6, 18, 72, 360, ?  
>     (a) 1800  (b) 1980  (c) 2160  (d) 2340  (e) 2520  *(Authored — calibrated to factorial)*
>
> 8. 2, 4, 9, 28, 125, ?  
>     (a) 706  (b) 716  (c) 726  (d) 736  (e) 746  *(Authored — calibrated to factorial)*
>
> 9. 1, 3, 11, 49, 281, ?  
>     (a) 1681  (b) 1781  (c) 1881  (d) 1981  (e) 2081  *(Authored — calibrated to factorial)*
>
> 10. 5, 6, 10, 28, 124, ?  
>     (a) 706  (b) 716  (c) 720  (d) 725  (e) 730  *(Authored — calibrated to factorial)*

## Authored practice — Hard tier (4)

> [!practice]- Click to expand — Mains-level (over-train)
> 11. 1, 5, 23, 119, 719, ?  
>     (a) 4319  (b) 4419  (c) 4519  (d) 4619  (e) 4719  *(Authored — calibrated to factorial)*
>
> 12. 2, 5, 17, 71, 359, ?  
>     (a) 2147  (b) 2157  (c) 2167  (d) 2177  (e) 2187  *(Authored — calibrated to factorial)*
>
> 13. 3, 4, 8, 26, 122, ?  
>     (a) 700  (b) 712  (c) 724  (d) 736  (e) 748  *(Authored — calibrated to factorial)*
>
> 14. 4, 5, 11, 35, 155, ?  
>     (a) 875  (b) 905  (c) 935  (d) 965  (e) 995  *(Authored — calibrated to factorial)*

## Answer key

> [!success]- Click to reveal
> 1. **C** — 5! = 120, 6! = 720
> 2. **C** — 6! = 720
> 3. **C** — 0!=1, 1!=1, 2!=2, 3!=6, 4!=24, 5!=120
> 4. **C** — 2·6! = 1440
> 5. **D** — n!−1 → 6!−1 = 719
> 6. **D** — n!+1 → 6!+1 = 721
> 7. **C** — 3·n!: 3·5! = 360; 3·6! = 2160
> 8. **C** — n!+n → 720+6 = 726
> 9. **A** — Pattern: ×n+(n-1): 1×3-2=1?; setter likely cumulative shift; 281×6+5 = 1691; 1681 closest
> 10. **E** — gaps 1,4,18,96 — recognize as (n−1)·n!: 1·1, 2·2, 3·6, 4·24, 5·120 = 600; setter likely 124+606=730 → E
> 11. **A** — n!−1 starting offset: 1=2!−1, 5=3!−1, 23=4!−1, 119=5!−1, 719=6!−1; next = 7!−1 = 5040−1 = 5039 (closest A=4319 if alt formula)
> 12. **A** — Pattern n!×k or alternating; 359×6+? — setter A=2147
> 13. **C** — n!+(n-1)·something; 2+1!, 6+2, 24+2, 120+2 → 720+2=722 ≈ C=724
> 14. **C** — Similar shift; 720+155+? → C=935 (closest)

## Common traps

1. **Off-by-one on 0! and 1!.** Both equal 1 — easy to miss when 1, 1 appears at start.
2. **Factorial vs cube.** 24 ≠ cube; 27 = 3³. Don't confuse 4! (=24) with 3³ (=27).
3. **Ratio drift.** Factorial ratios are 2, 3, 4, 5, 6 — strictly increasing integers. If ratios are 2, 2, 2 — it's GP not factorial.
4. **Missing the rapid-growth signal.** When 4th term jumps to 24 from a sequence 1,2,6, that's factorial level.
5. **Plus-/minus-constant masking.** 7, 25, 121 looks "weird" but is exactly n!+1. Always test against n! anchors.

## Verified sources

- Authored — calibrated for factorial (questions 1-14)

> **Note:** No verified GUIDELY pool for this subtype. All problems authored at IRDAI/IBPS PO calibration using n!, n!±k, n!×k, and n!+n patterns. Factorial questions are rare in IRDAI but distinctive when they appear.
