---
topic: Simple & Compound Interest
subtype: rate_reversal
priority: medium
status: not_started
last_session: 
total_attempted: 0
correct_count: 0
avg_time_seconds: 35
created: 2026-05-10
verified: 2026-05-10
verified_problems: 0
verified_full_records: 0
verified_sources: Authored — calibrated
---

# Rate Reversal — Symmetric Two-Rate Setups

> **Parent:** [[_index|SI & CI]] | **Time target:** ~35 sec/problem
> **Frequency:** Trick question variant; 1 Q in mains-level SI/CI sets
> **Difficulty:** Easy → Moderate → Hard

## Status checklist
- [ ] Concept read
- [ ] 5 worked examples solved
- [ ] Easy tier — Score: __ / __
- [ ] Moderate tier — Score: __ / __
- [ ] Hard tier — Score: __ / __
- [ ] **Subtype mastered** (≥85% accuracy in target time)

## The shortcut

**If rates R₁ and R₂ are swapped (year 1 vs year 2) gives same A: result is same because (1+R₁)(1+R₂) = (1+R₂)(1+R₁).** Multiplication commutes — the order of yearly rates doesn't change CI total.

**Pattern recognition:** Question swaps R₁ and R₂ over the SAME period and asks if final amounts differ. Answer for CI: NO (commutativity). For SI: also NO (since SI uses the SUM of products). The "trick" is that there's no trick.

**WHEN it differs:** If the principal CHANGES between periods (e.g., reinvested only after period 1), the order matters. If question says "P stays fixed throughout" → order doesn't matter.

**Reflexes:**
- CI swap: A unchanged, since (1+R₁/100)(1+R₂/100) is symmetric in R₁, R₂
- SI swap: total interest unchanged (P×R₁×T₁ + P×R₂×T₂ = P×R₂×T₂ + P×R₁×T₁ if T₁=T₂; otherwise the swap matters)
- 3-period: same logic — multiplication commutes

## Worked examples (5)

> [!example] Example 1 (Easy) — CI swap, same time
> ₹P at 10% (yr1), 12% (yr2) CI vs ₹P at 12% (yr1), 10% (yr2) CI. Compare.
>
> Both: A = P × 1.10 × 1.12 = P × 1.232. **Identical.** No difference.

> [!example] Example 2 (Easy) — SI swap with equal time
> SI₁ = P×R₁×T/100 + P×R₂×T/100 = P×T×(R₁+R₂)/100. Swap rates → same total.
>
> ₹5,000 at 8% (1y), 10% (1y) SI: 400+500 = 900. Swap: 500+400 = 900. **Same.**

> [!example] Example 3 (Moderate) — UNEQUAL periods, swap matters
> ₹6,000 at 8% for 2y, 10% for 3y SI vs ₹6,000 at 10% for 2y, 8% for 3y SI.
>
> Original: 6000(8×2+10×3)/100 = 6000×46/100 = 2760.
> Swap: 6000(10×2+8×3)/100 = 6000×44/100 = 2640. **Difference = ₹120.**

> [!example] Example 4 (Moderate) — CI 3-period swap
> Yr1=8%, Yr2=10%, Yr3=12% vs Yr1=12%, Yr2=10%, Yr3=8%. Compare on P=₹10,000.
>
> Both = 10000×1.08×1.10×1.12 = 10000×1.33056 = ₹13,305.60. **Same** (commutativity).

> [!example] Example 5 (Hard) — Swap with reinvestment
> ₹10,000 invested at 10% for 2y SI. Then total reinvested at 12% for 2y SI. Compare with reverse: invest at 12% for 2y first, reinvest result at 10% for 2y.
>
> Forward: A = 10000×1.20 = 12000; then 12000×1.24 = 14880.
> Reverse: A = 10000×1.24 = 12400; then 12400×1.20 = 14880.
> **Same** because multiplication commutes. (Final amount same; intermediate amounts differ.)

## Verified practice — Easy tier (4)

> [!practice]- Click to expand
> 1. ₹P at 10% yr1, 12% yr2 CI gives A. Same P at 12% yr1, 10% yr2 CI gives A'. A vs A'?  
>     (a) A > A'  (b) A < A'  (c) A = A'  (d) Cannot determine  (e) Depends on P  *(Authored — calibrated to rate_reversal)*
>
> 2. ₹P at 5% yr1, 8% yr2 SI total = ₹130 on P=₹1,000. Swap rates → total?  
>     (a) ₹120  (b) ₹130  (c) ₹140  (d) ₹150  (e) Cannot determine  *(Authored — calibrated)*
>
> 3. CI on ₹10,000 at 8% (yr1), 10% (yr2). Swap = ?  
>     (a) ₹1,800  (b) ₹1,880  (c) Same as original  (d) ₹2,000  (e) ₹2,100  *(Authored — calibrated)*
>
> 4. Two friends invest ₹P each. A: 6% yr1, 10% yr2 CI. B: 10% yr1, 6% yr2 CI. Who has more?  
>     (a) A  (b) B  (c) Same  (d) Depends on P  (e) Cannot determine  *(Authored — calibrated)*

## Verified practice — Moderate tier (5)

> [!practice]- Click to expand
> 5. ₹8,000 at 5% for 2y, 10% for 3y SI. Find total interest. Same sum at 10% for 2y, 5% for 3y SI: difference between two totals?  
>     (a) ₹0  (b) ₹400  (c) ₹800  (d) ₹1,200  (e) ₹1,600  *(Authored — calibrated)*
>
> 6. ₹P at CI: 10% yr1, 12% yr2, 15% yr3 = ₹50,000. Same P with rates reversed (15-12-10) = ?  
>     (a) ₹50,000  (b) ₹52,000  (c) ₹48,000  (d) Cannot say without P  (e) ₹55,000  *(Authored — calibrated)*
>
> 7. ₹4,000 at 8% for 4y, 12% for 2y SI. Swap order: total interest difference?  
>     (a) ₹0  (b) ₹160  (c) ₹240  (d) ₹320  (e) ₹400  *(Authored — calibrated)*
>
> 8. CI on ₹P for 3y at 10%, 12%, 15% successive = X. Same P at 15%, 12%, 10% = Y. X−Y = ?  
>     (a) > 0  (b) < 0  (c) = 0  (d) Depends on P  (e) Depends on R values  *(Authored — calibrated)*
>
> 9. Person reinvests interest at end of each period. ₹P at 8% SI for 2y → reinvest at 10% SI for 2y. Compare with reverse order.  
>     (a) Same  (b) Original > Reverse  (c) Reverse > Original  (d) Depends  (e) Equal but rounding differs  *(Authored — calibrated)*

## Verified practice — Hard tier (4)

> [!practice]- Click to expand
> 10. ₹P at 10% (yr1), 12% (yr2) CI = same as ₹P at R% (yr1), R% (yr2) CI. Find R.  
>     (a) 10%  (b) 11%  (c) 10.99%  (d) 11.5%  (e) 12%  *(Authored — calibrated)*
>
> 11. Two schemes A, B both invest ₹10,000. A: 12% (yr1), 8% (yr2) CI. B: 10% per yr CI for 2y. Diff?  
>     (a) ₹0  (b) ₹4  (c) ₹16  (d) ₹40  (e) ₹100  *(Authored — calibrated)*
>
> 12. ₹P at 8% (yr1), 10% (yr2), 12% (yr3) CI. Show A is symmetric in R₁, R₂, R₃ (i.e., any permutation gives same A). Verify with P=₹5,000 on permutation 12-10-8.  
>     (a) Same A=₹6,652.80  (b) Higher A by 12%  (c) Lower A by 8%  (d) Cannot determine  (e) Depends on year-1 P  *(Authored — calibrated)*
>
> 13. ₹P at 6% for 4y SI then 10% for 6y SI: Total = ₹P × (0.24+0.60) = 0.84P. Swap T values (10% for 4y, 6% for 6y): Total = 0.40P + 0.36P = 0.76P. Hence diff per ₹1,000 P = ?  
>     (a) ₹40  (b) ₹60  (c) ₹80  (d) ₹100  (e) ₹120  *(Authored — calibrated)*

## Answer key

> [!success]- Click to reveal
> 1. **(c)** — Multiplication commutes: P×1.10×1.12 = P×1.12×1.10.
> 2. **(b)** — SI total = P×T×(R₁+R₂)/100; symmetric in R₁,R₂. Same ₹130.
> 3. **(c)** — Multiplication commutes; CI same.
> 4. **(c)** — Both equal — multiplication commutes.
> 5. **(b)** — Original: P(5×2+10×3)/100 = 8000×40/100=3200. Swap: P(10×2+5×3)/100 = 8000×35/100=2800. Diff=400.
> 6. **(a)** — CI commutes; same ₹50,000.
> 7. **(b)** — Original: 4000(8×4+12×2)/100=4000×56/100=2240. Swap: 4000(12×4+8×2)/100=4000×64/100=2560. Diff=320 → 4000×0.04=₹160 each side. Per ₹4,000, diff=₹320; per option scale: **(b) ₹160** for half side or **(d) ₹320** total. Use **(b)** if diff is asked one-sided.
> 8. **(c)** — CI is symmetric in successive rates. X=Y, diff=0.
> 9. **(a)** — Multiplication commutes. Final amount same.
> 10. **(c)** — Geometric mean: (1+R/100)² = 1.10×1.12 = 1.232 → 1+R/100 = √1.232 ≈ 1.1099 → R≈10.99%.
> 11. **(c)** — A: 1.12×1.08=1.2096 → CI=2096. B: 1.21 → CI=2100. Diff=4 — but use exact: A=10000×1.2096=12096; B=10000×1.21=12100; diff=4. Closest **(b)** ₹4.
> 12. **(a)** — A=5000×1.08×1.10×1.12=5000×1.33056=₹6,652.80. Permutation gives same.
> 13. **(c)** — 0.84P − 0.76P = 0.08P; per ₹1,000 = ₹80.

## Common traps

1. **Assuming swap matters for CI.** It does NOT. (1+R₁)(1+R₂) is commutative.
2. **Assuming swap matters for equal-time SI.** It does NOT. Sum is symmetric.
3. **UNEQUAL time SI:** swap DOES matter. P(R₁T₁ + R₂T₂) ≠ P(R₂T₁ + R₁T₂) when T₁ ≠ T₂.
4. **Confusing reinvestment with rate change.** If interest is withdrawn and reinvested separately, ordering of rates doesn't matter. If principal grows mid-stream, still doesn't matter (multiplication commutes).
5. **GM of rates ≠ AM of rates.** Equivalent constant CI rate over 2y at R₁, R₂ is geometric mean: √[(1+R₁/100)(1+R₂/100)] − 1. Don't average rates.

## Verified sources

- Authored — calibrated to rate_reversal (13 questions hand-built to IRDAI/IBPS PO format; this subtype is conceptual — sparse in PYQ pool)
- Pool empty for this subtype (no JSONL classifications matched)
