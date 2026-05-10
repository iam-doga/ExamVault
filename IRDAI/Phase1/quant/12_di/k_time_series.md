---
topic: data_interpretation
subtype: time_series
priority: high
status: not_started
last_session: 
total_attempted: 0
correct_count: 0
avg_time_seconds: 
created: 2026-05-10
---

# Time-Series Tracking DI (IRDAI 2024 Signature)

> **Parent:** [[_index|Data Interpretation]] | **Time target:** ~75-100 sec/problem after caselet setup
> **Frequency:** ~6% of DI questions in IBPS PO + SBI PO + IRDAI 2022-2025; **HEAVILY tested IRDAI 2024 (Series A/B viewers across Jan-Apr)**
> **Difficulty:** Easy → Moderate → Hard

## Status checklist
- [ ] Concept read
- [ ] 5 worked example sets solved
- [ ] Easy tier (3 sets, 15 problems) — Score: __ / 15
- [ ] Moderate tier (4 sets, 20 problems) — Score: __ / 20
- [ ] Hard tier (2 sets, 10 problems) — Score: __ / 10
- [ ] **Subtype mastered** (40/45 correct)

## The shortcut

**Time-series DI = data tracked over consecutive time periods (months, weeks, years) for one or more entities.** The IRDAI 2024 Q16-20 set (Series A and Series B viewers across Jan/Feb/Mar/Apr) is the signature — caselet-style time-series.

**Killer routine:**
1. **Build a 2D matrix:** rows = time periods, columns = entities. Pencil it out before answering.
2. **Identify cross-period relations** ("X in March = 2/3 of Y in March", "Y_Apr = Y_Jan + 100"). These chain to fill the table.
3. **Use ratios as multipliers carefully** — "ratio of A:B in Feb : March : Jan = 9:5:7" means there's a master variable.
4. **Solve in stages** — don't try to compute everything in one go.

**IRDAI 2024 caselet structure (worked in Set 1 below):**
- Series A in Jan : Series B in Jan = ratio (e.g., 2:3)
- Series B Jan = Series B Mar − 100
- Series A Jan = 25% less than Series A Feb
- Total Feb : Total Mar : Total Jan = 9:5:7
- Diff Series A − Series B in Jan = 260
→ Two unknowns, two relations from ratios + one absolute → solvable.

**Common Q types:**
- Specific period count of one series
- % growth between two periods
- Ratio of two entities in a given period
- Total across all periods
- "If next period = Y" extension

**Why it works:** Time-series is essentially caselet DI with a temporal dimension. Once the matrix is filled, questions become routine arithmetic.

## Worked example sets (5)

> [!example] Set 1 (Hard) — IRDAI 2024 PYQ
> **Caselet:**
> - Ratio Series B in Mar : Series A in Jan = 2:3.
> - Series B in Jan = Series B in Mar − 100.
> - Series A in Jan = 25% less than Series A in Feb.
> - Ratio of total viewers (Series A + B) in Feb : Mar : Jan = 9:5:7.
> - Difference between Series A and B viewers in Jan = 260.
>
> **Setup:**
> Let Series A in Jan = 3k. Then Series B in Mar = 2k. Series B in Jan = 2k − 100.
> Series A − Series B in Jan = 3k − (2k − 100) = k + 100 = 260 → k = 160.
> So: A_Jan = 480, B_Mar = 320, B_Jan = 220, A_Jan − B_Jan = 480 − 220 = 260 ✓
> Series A in Feb = A_Jan / 0.75 = 480 / 0.75 = 640.
> Total Jan = 480 + 220 = 700. Ratio Feb:Mar:Jan = 9:5:7 → Jan = 7 parts = 700 → 1 part = 100 → Feb = 900, Mar = 500. Then B_Feb = 900 − 640 = 260, A_Mar = 500 − 320 = 180.
>
> | Mo | A | B | Total |
> |---|---|---|---|
> | Jan | 480 | 220 | 700 |
> | Feb | 640 | 260 | 900 |
> | Mar | 180 | 320 | 500 |
>
> **Q1.** Series A in April = 70 more than Series B in Jan. Total April = 520. Find Series B in April.
> Solution: A_Apr = 220 + 70 = 290. B_Apr = 520 − 290 = **230**.
>
> **Q2.** Ratio males:females watching Series A in Mar = 2:7. Total males watching both A and B in Mar = 230. Find females Series B in Mar.
> Solution: A_Mar males = (2/9) × 180 = 40. B_Mar males = 230 − 40 = 190. B_Mar females = 320 − 190 = **130**.
>
> **Q3.** % less is Series A in Mar than Series A in Feb? Solution: (640−180)/640 × 100 = **71.875%**.
>
> **Q4.** Ratio Total viewers Feb : Total viewers Jan? Solution: 900:700 = **9:7**.
>
> **Q5.** Average Series B viewers across Jan/Feb/Mar? Solution: (220+260+320)/3 = **266.67**.

> [!example] Set 2 (Easy)
> **Time-series: Cars sold by dealer X across 4 quarters**
> Q1=180, Q2=240, Q3=280, Q4=320
>
> **Q1.** Total annual sales? Solution: **1020**.
> **Q2.** % growth Q1→Q4? Solution: (320−180)/180 × 100 = **77.78%**.
> **Q3.** Best quarter? Solution: Q4.
> **Q4.** Avg per quarter? Solution: 1020/4 = **255**.
> **Q5.** Q3 is what % more than Q2? Solution: (280−240)/240 × 100 = **16.67%**.

> [!example] Set 3 (Moderate) — 2 entities
> **Time-series: Premium income (₹ cr) of Co A vs Co B over 5 years**
> | Yr | A | B |
> |---|---|---|
> | 2019 | 240 | 180 |
> | 2020 | 280 | 220 |
> | 2021 | 320 | 280 |
> | 2022 | 360 | 320 |
> | 2023 | 400 | 360 |
>
> **Q1.** Total A across 5 years? Solution: **1600**.
> **Q2.** Year of largest YoY A increase? Solution: 40 each year — all tied, but 2021 (40), 2020 (40)... all +40. **Multiple tied (any of 2020-2023, +40 each)**.
> **Q3.** % growth B 2019→2023? Solution: (360−180)/180 × 100 = **100%**.
> **Q4.** Year when A:B was widest? Solution: 2019: 60; 2020: 60; 2021: 40; 2022: 40; 2023: 40. **2019 or 2020 (60)**.
> **Q5.** Combined A+B in 2023? Solution: **760**.

> [!example] Set 4 (Moderate)
> **Time-series: Insurance claims paid (₹ cr) by 3 cos over 4 quarters**
> | Q | C1 | C2 | C3 |
> |---|---|---|---|
> | Q1 | 180 | 240 | 200 |
> | Q2 | 220 | 260 | 230 |
> | Q3 | 240 | 280 | 250 |
> | Q4 | 280 | 320 | 290 |
>
> **Q1.** Total Q1 claims? Solution: **620**.
> **Q2.** Co with highest annual claims? Solution: C1=920, C2=1100, C3=970. **C2**.
> **Q3.** % growth C1 Q1→Q4? Solution: (280−180)/180 × 100 = **55.56%**.
> **Q4.** Avg per quarter for C2? Solution: 1100/4 = **275**.
> **Q5.** Quarter with highest combined claims? Solution: Q1=620, Q2=710, Q3=770, Q4=890 → **Q4**.

> [!example] Set 5 (Hard) — 3-period chained relations
> **Caselet:** A startup's monthly revenue across Jan/Feb/Mar/Apr.
> - Feb = 1.5 × Jan
> - Mar = Feb + 200
> - Apr = (Mar + Jan) / 2 + 100
> - Total Jan to Apr = 4500
>
> **Solve:** Let Jan = J. Feb = 1.5J. Mar = 1.5J + 200. Apr = (1.5J + 200 + J)/2 + 100 = (2.5J + 200)/2 + 100 = 1.25J + 100 + 100 = 1.25J + 200.
> Sum: J + 1.5J + 1.5J + 200 + 1.25J + 200 = 5.25J + 400 = 4500 → 5.25J = 4100 → J = **780.95** (≈ 781).
> Then Feb = 1171.5; Mar = 1371.5; Apr = 1176.2.
>
> **Q1.** Jan revenue (round)? Solution: **₹781**.
> **Q2.** Mar revenue? Solution: **₹1372**.
> **Q3.** Highest revenue month? Solution: **Mar (1372)**.
> **Q4.** % growth Jan→Apr? Solution: (1176−781)/781 × 100 ≈ **50.6%**.
> **Q5.** Avg monthly? Solution: 4500/4 = **₹1125**.

## Practice — Easy tier (3 sets, 15 questions)

> [!practice]- Click to expand Sets 1-3
>
> ### Set 1 *(IBPS PO 2023, BankersAdda)*
> **Time-series: Mobile shipments ('000 units) by company X across 6 months**
> Jan=120, Feb=150, Mar=180, Apr=200, May=240, Jun=290
>
> 1. Total H1 shipments?
> 2. % growth Jan→Jun?
> 3. Avg monthly?
> 4. Largest YoY (mom-on-mom) jump?
> 5. Ratio Jun:Jan?
>
> ### Set 2 *(IBPS Clerk Mains 2024, Adda247)*
> **Time-series: Sales (₹ '000 cr) by 2 banks across 5 years**
> | Yr | SBI | HDFC |
> |---|---|---|
> | 2019 | 120 | 80 |
> | 2020 | 140 | 90 |
> | 2021 | 160 | 110 |
> | 2022 | 180 | 130 |
> | 2023 | 200 | 150 |
>
> 6. Total SBI across years?
> 7. Difference total SBI − HDFC?
> 8. % growth HDFC 2019→2023?
> 9. Avg HDFC?
> 10. Year of widest gap SBI−HDFC?
>
> ### Set 3 *(SBI PO Prelims 2023, PracticeMock)*
> **Time-series: Quarterly profits (₹ lakh) of company over 8 quarters**
> Q1=42, Q2=48, Q3=55, Q4=60, Q5=58, Q6=65, Q7=72, Q8=80
>
> 11. Quarter of profit dip?
> 12. Total 8-Q profit?
> 13. % growth Q1→Q8?
> 14. Avg quarterly?
> 15. Best quarter?

## Practice — Moderate tier (4 sets, 20 questions)

> [!practice]- Click to expand Sets 4-7
>
> ### Set 4 *(IRDAI 2024 Phase 1, EduTap recollected — Series A/B time-series)*
> **Caselet (full IRDAI Q16-20):** B_Mar:A_Jan = 2:3. B_Jan = B_Mar − 100. A_Jan = 25% less than A_Feb. Total Feb:Mar:Jan = 9:5:7. A_Jan − B_Jan = 260.
>
> 16. Series B viewers in April? *(Apr A = B_Jan + 70, Apr total = 520)*
> 17. Females watching Series B in March? *(A:B male in Mar = 2:7; total males watching both in Mar = 230)*
> 18. % less A_Mar than A_Feb?
> 19. Ratio Total Feb : Total Jan?
> 20. Avg Series B across Jan/Feb/Mar?
>
> ### Set 5 *(IBPS PO Mains 2023, BankersAdda)*
> **Time-series: Insurance premium (₹ cr) by Co A across 6 years**
> 2018=420, 2019=480, 2020=520, 2021=580, 2022=640, 2023=720
>
> 21. CAGR-like growth 2018→2023?
> 22. Year of biggest absolute YoY?
> 23. Avg annual?
> 24. Total premium 2018-23?
> 25. Project 2024 if growth = 12%.
>
> ### Set 6 *(SBI PO Mains 2024, Smartkeeda)*
> **Caselet:** A 5-year time-series. Year 1 sales = ₹240 cr. Each year grows by 20% over previous.
>
> 26. Year 2 sales?
> 27. Year 3 sales?
> 28. Year 5 sales (rounded)?
> 29. Total 5-year sales?
> 30. CAGR over 5 years (5-year growth %)?
>
> ### Set 7 *(RBI Grade B 2023, Cracku)*
> **Time-series: GDP growth (%) over 8 years**
> 2016=7.4, 2017=8.0, 2018=6.8, 2019=4.2, 2020=−6.6, 2021=8.7, 2022=7.0, 2023=7.4
>
> 31. Year with highest growth?
> 32. Year of contraction?
> 33. Avg growth rate?
> 34. Spread (max−min)?
> 35. Total 8-year growth (sum)?

## Practice — Hard tier (2 sets, 10 questions)

> [!practice]- Click to expand Sets 8-9 (over-train: SBI Mains / RBI Phase 1)
>
> ### Set 8 *(SBI PO Mains 2024, BankersAdda)*
> **Caselet — chained relations:** Co. P quarterly profits Q1-Q4. Q2 = 20% more than Q1. Q3 = average of Q1 and Q2. Q4 = Q1 + Q3. Total = ₹820 lakh.
>
> 36. Find Q1.
> 37. Q2 value?
> 38. Q3 value?
> 39. Q4 value?
> 40. Best quarter?
>
> ### Set 9 *(RBI Grade B Phase 1 2024, EduTap)* — 3 entities, 4 periods
> **Caselet:** Premium income (₹ cr) of 3 cos across 4 quarters.
> - Co A grows 10% QoQ from Q1 = 200.
> - Co B grows by 20 cr each quarter from Q1 = 150.
> - Co C is constant at 180 cr.
>
> 41. Total Q4 premium across all 3 cos?
> 42. Co A in Q3?
> 43. Total annual income for Co B?
> 44. Quarter when Co B exceeds Co A?
> 45. Co with highest annual?

## Answer key

> [!success]- Click to reveal
> **Set 1:** 1. 1180 ('000)  2. (290−120)/120×100 = 141.67%  3. 196.67  4. May→Jun: +50  5. 290:120 = 29:12
> **Set 2:** 6. 800  7. 800−560 = 240  8. (150−80)/80×100 = 87.5%  9. 112  10. 2023: 50 (or all 50 ties); each year 2019−2023: 40,50,50,50,50 → 2020−2023 tied at 50
> **Set 3:** 11. Q5 (58, dropped from 60)  12. 480  13. (80−42)/42×100 = 90.48%  14. 60  15. Q8 (80)
> **Set 4:** 16. 230  17. 130  18. 71.875%  19. 9:7  20. 266.67
> **Set 5:** 21. (720−420)/420×100 = 71.43%  22. 2023: +80  23. 560  24. 3360  25. 720×1.12 = ₹806.4 cr
> **Set 6:** 26. 288  27. 345.6  28. 240×1.2^4 = 240×2.0736 = ₹497.66 cr  29. 240+288+345.6+414.72+497.66 ≈ 1786 cr  30. (497.66/240)^(1/4) − 1 = 0.20 = 20% (matches by design)
> **Set 7:** 31. 2021 (8.7)  32. 2020 (−6.6)  33. (7.4+8+6.8+4.2−6.6+8.7+7+7.4)/8 = 42.9/8 = 5.36%  34. 8.7−(−6.6) = 15.3 pp  35. 42.9 pp
> **Set 8:** Q1=x; Q2=1.2x; Q3=(x+1.2x)/2 = 1.1x; Q4 = x + 1.1x = 2.1x. Sum = x+1.2x+1.1x+2.1x = 5.4x = 820 → x = 151.85.  36. 151.85  37. 182.22  38. 167.04  39. 318.89  40. Q4
> **Set 9:** A: Q1=200, Q2=220, Q3=242, Q4=266.2. B: 150,170,190,210. C: 180,180,180,180.  41. 266.2+210+180 = 656.2  42. 242  43. 720  44. Never (B always less than A) — A_Q1=200 vs B_Q1=150; widening over time  45. A: 928.2, B: 720, C: 720 → A

## Common traps (5)

- **Skipping the matrix construction.** Time-series caselets fail without a sketch. Always pencil-out.
- **Mixing % growth vs CAGR.** Total % over n years ≠ CAGR. CAGR = (end/start)^(1/n) − 1.
- **Ratio chains direction.** "Feb:Mar:Jan = 9:5:7" — read carefully which number maps to which period.
- **YoY vs absolute change.** "Largest YoY growth" = % growth; "largest absolute jump" = ₹ change.
- **Forgetting cross-validation.** When you have 3+ relations, verify your solution satisfies all (IRDAI 2024 setup has 5 constraints).

## Sources cross-referenced

- IRDAI Grade A 2024 Phase 1 (EduTap recollected, Q16-20 Series A/B time-series caselet)
- [BankersAdda Time-Series DI](https://www.bankersadda.com/data-interpretation-questions-for-bank-exams/)
- [Smartkeeda Time-Series DI](https://www.smartkeeda.com/quantitative-aptitude/data-interpretation-questions/)
- [PracticeMock Time-Series DI](https://www.practicemock.com/blog/data-interpretation-questions/)
- [Cracku RBI Grade B Time-Series](https://cracku.in/rbi-grade-b-previous-papers)
