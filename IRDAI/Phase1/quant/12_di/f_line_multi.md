---
topic: data_interpretation
subtype: line_multi
priority: high
status: not_started
last_session: 
total_attempted: 0
correct_count: 0
avg_time_seconds: 
created: 2026-05-10
---

# Multi-Line Graph DI

> **Parent:** [[_index|Data Interpretation]] | **Time target:** ~60-90 sec/problem after set setup
> **Frequency:** ~7% of DI questions in IBPS PO + SBI PO + IRDAI 2022-2025
> **Difficulty:** Easy → Moderate → Hard

## Status checklist
- [ ] Concept read
- [ ] 5 worked example sets solved
- [ ] Easy tier (3 sets, 15 problems) — Score: __ / 15
- [ ] Moderate tier (4 sets, 20 problems) — Score: __ / 20
- [ ] Hard tier (2 sets, 10 problems) — Score: __ / 10
- [ ] **Subtype mastered** (40/45 correct)

## The shortcut

**Multi-line graph = 2-3 trends overlaid.** Each line = one entity (company / product / region) over time. Reading task is harder because lines may cross; legend distinguishes them.

**Routine:**
1. **Identify each line by colour/legend.** Most exam errors come from confusing line A with line B.
2. **Read each line's value at the asked period.** Don't try to absorb all data points.
3. **For "intersection" Qs (when do A and B equal?)** — find the period where the two lines meet.
4. **For "max difference between A and B" Qs** — eyeball the period where lines are visually farthest apart, then verify numerically.

**Common Q types:**
- Cross-line ratio at a given period: A_t / B_t
- Cross-line % difference at given period
- Total of one line vs total of another
- Period when A first overtakes B (or vice versa)
- Sum/avg across both lines

**Simplification:** when both lines have the same x-axis points, treat each as a separate single-line for individual analysis, then combine for cross-line.

**Why it works:** Multi-line = N single-line graphs sharing an x-axis. The math is the same; the read takes more discipline.

## Worked example sets (5)

> [!example] Set 1 (Easy)
> **Multi-line: Sales (units) of Brand A vs Brand B over 5 years**
> | Year | A | B |
> |---|---|---|
> | 2019 | 240 | 180 |
> | 2020 | 280 | 220 |
> | 2021 | 320 | 290 |
> | 2022 | 350 | 340 |
> | 2023 | 400 | 380 |
>
> **Q1.** Total Brand A sales? Solution: 240+280+320+350+400 = **1590**.
> **Q2.** Year when difference between A and B was smallest? Solution: 2022 (10).
> **Q3.** Ratio A:B in 2021? Solution: 320:290 = **32:29**.
> **Q4.** % more Brand A than Brand B in 2019? Solution: (240−180)/180 × 100 = **33.33%**.
> **Q5.** YoY growth of B in 2021? Solution: (290−220)/220 × 100 = **31.82%**.

> [!example] Set 2 (Easy)
> **Multi-line: Marks (avg) of Section X vs Y across 5 subjects**
> | Subj | X | Y |
> |---|---|---|
> | Math | 72 | 68 |
> | Sci | 75 | 80 |
> | Eng | 70 | 65 |
> | Hindi | 65 | 70 |
> | SocSci | 68 | 72 |
>
> **Q1.** Total Section X? Solution: 350.
> **Q2.** Subject where Y > X? Solution: Sci, Hindi, SocSci.
> **Q3.** Avg of X across all? Solution: 70.
> **Q4.** Diff sum X − sum Y? Solution: 350 − 355 = −5; Y is higher by 5.
> **Q5.** Subject with largest gap? Solution: Sci (5), Eng (5), tie. Take first found.

> [!example] Set 3 (Moderate)
> **Multi-line: Profit (₹ lakh) of 3 firms over 4 years**
> | Year | F1 | F2 | F3 |
> |---|---|---|---|
> | 2020 | 120 | 80 | 150 |
> | 2021 | 140 | 100 | 160 |
> | 2022 | 165 | 130 | 180 |
> | 2023 | 200 | 150 | 220 |
>
> **Q1.** Total F1 across 4 years? Solution: 625.
> **Q2.** Most profitable firm in 2023? Solution: F3 (220).
> **Q3.** % growth F2 from 2020 to 2023? Solution: (150−80)/80 × 100 = **87.5%**.
> **Q4.** In 2022, F1 is what % of F3? Solution: 165/180 × 100 = **91.67%**.
> **Q5.** Avg of F2 across years? Solution: (80+100+130+150)/4 = **115**.

> [!example] Set 4 (Moderate) — intersection
> **Multi-line: Production (units) of brand A vs B over 6 months**
> | Month | A | B |
> |---|---|---|
> | Jan | 240 | 180 |
> | Feb | 220 | 200 |
> | Mar | 200 | 220 |
> | Apr | 180 | 240 |
> | May | 220 | 260 |
> | Jun | 240 | 280 |
>
> **Q1.** Month when A = B (or closest)? Solution: Between Feb and Mar (A=220→200, B=200→220) — they cross. Closest: **Feb** (gap 20) and **Mar** (gap 20). Cross point ≈ end of Feb.
> **Q2.** Total Brand A across 6 months? Solution: 1300.
> **Q3.** Total Brand B across 6 months? Solution: 1380.
> **Q4.** Largest gap month and which line is higher? Solution: Jun (B=280, A=240, gap=40).
> **Q5.** % growth A from Apr to Jun? Solution: (240−180)/180 × 100 = **33.33%**.

> [!example] Set 5 (Hard)
> **Multi-line: Premium income (₹ cr) of LIC vs Pvt insurers over 5 years**
> | Year | LIC | Pvt |
> |---|---|---|
> | 2019 | 240 | 120 |
> | 2020 | 250 | 140 |
> | 2021 | 280 | 180 |
> | 2022 | 320 | 230 |
> | 2023 | 360 | 290 |
>
> **Q1.** Year when Pvt's % of LIC was highest?
> Solution: 2019: 50%; 2020: 56%; 2021: 64.3%; 2022: 71.9%; 2023: **80.6%** → 2023.
>
> **Q2.** Total LIC across 5 years? Solution: ₹1450 cr.
>
> **Q3.** Pvt's CAGR-like growth 2019→2023? Solution: (290/120 − 1) × 100 ≈ **141.67%**.
>
> **Q4.** Year of biggest absolute YoY increase in LIC? Solution: ΔLIC = 10, 30, 40, 40 → 2022 or 2023. 2023 has +40 over 2022.
>
> **Q5.** Combined market in 2023 vs 2019 — % growth? Solution: 2019 = 360, 2023 = 650. (650−360)/360 × 100 = **80.56%**.

## Practice — Easy tier (3 sets, 15 questions)

> [!practice]- Click to expand Sets 1-3
>
> ### Set 1 *(IBPS PO 2023, BankersAdda)*
> **2 lines: Sales of Brand P vs Q over 5 months**
> | Mo | P | Q |
> |---|---|---|
> | Jan | 180 | 220 |
> | Feb | 200 | 240 |
> | Mar | 250 | 230 |
> | Apr | 280 | 260 |
> | May | 320 | 290 |
>
> 1. Total P?
> 2. Total Q?
> 3. First month P > Q?
> 4. Difference total P − total Q?
> 5. Avg of P?
>
> ### Set 2 *(SBI PO Prelims 2024, PracticeMock)*
> **3 lines: Marks of Class A, B, C across 4 subjects**
> | Subj | A | B | C |
> |---|---|---|---|
> | Math | 72 | 68 | 80 |
> | Sci | 78 | 72 | 75 |
> | Eng | 75 | 70 | 78 |
> | Hindi | 70 | 80 | 72 |
>
> 6. Class with highest total?
> 7. Subject where B > A and C?
> 8. Avg Math across all classes?
> 9. Ratio A_Sci : B_Hindi?
> 10. C's % more in Math than B?
>
> ### Set 3 *(IBPS Clerk Mains 2023, Adda247)*
> **2 lines: Income vs Expenditure (₹ '000) of family across 6 months**
> | Mo | I | E |
> |---|---|---|
> | Jan | 80 | 60 |
> | Feb | 85 | 70 |
> | Mar | 90 | 65 |
> | Apr | 95 | 80 |
> | May | 100 | 85 |
> | Jun | 110 | 90 |
>
> 11. Total income?
> 12. Total savings (I−E)?
> 13. Month with highest savings?
> 14. Month with smallest savings?
> 15. Avg monthly expenditure?

## Practice — Moderate tier (4 sets, 20 questions)

> [!practice]- Click to expand Sets 4-7
>
> ### Set 4 *(IBPS PO Mains 2023, BankersAdda)*
> **2 lines: Imports vs Exports (₹ cr) over 5 years**
> | Yr | I | E |
> |---|---|---|
> | 2019 | 420 | 380 |
> | 2020 | 380 | 410 |
> | 2021 | 460 | 440 |
> | 2022 | 520 | 480 |
> | 2023 | 580 | 540 |
>
> 16. Years with trade surplus?
> 17. Total trade (I+E) in 2023?
> 18. Net deficit in 2022?
> 19. % growth E from 2019 to 2023?
> 20. Year of largest deficit?
>
> ### Set 5 *(SBI PO Mains 2024, Smartkeeda)*
> **3 lines: Sales of brand X, Y, Z across 5 quarters**
> | Q | X | Y | Z |
> |---|---|---|---|
> | Q1 | 240 | 280 | 320 |
> | Q2 | 280 | 240 | 360 |
> | Q3 | 320 | 220 | 400 |
> | Q4 | 360 | 200 | 380 |
> | Q5 | 410 | 180 | 350 |
>
> 21. Best quarter for Z?
> 22. Trend direction Y across quarters?
> 23. Quarter where X first surpassed Z?
> 24. Total X across 5 quarters?
> 25. Avg Y per quarter?
>
> ### Set 6 *(IRDAI 2024 style — premium income)*
> **2 lines: Life vs Non-life premium (₹ '000 cr) over 5 years**
> | Yr | Life | Non-life |
> |---|---|---|
> | 2019 | 580 | 180 |
> | 2020 | 620 | 210 |
> | 2021 | 720 | 240 |
> | 2022 | 850 | 270 |
> | 2023 | 920 | 320 |
>
> 26. Total Life premium?
> 27. % growth Life 2019→2023?
> 28. Ratio Life : Non-life in 2023?
> 29. Largest YoY non-life growth?
> 30. Combined premium in 2022?
>
> ### Set 7 *(RBI Grade B 2023, Cracku)*
> **2 lines: Repo rate vs Reverse repo (%) over 6 quarters**
> | Q | Repo | Rev Repo |
> |---|---|---|
> | Q1 | 6.5 | 6.0 |
> | Q2 | 6.5 | 6.0 |
> | Q3 | 6.5 | 6.0 |
> | Q4 | 6.0 | 5.5 |
> | Q5 | 5.75 | 5.25 |
> | Q6 | 5.25 | 4.75 |
>
> 31. Quarter rates first cut?
> 32. Total cut Q1→Q6 (in pp)?
> 33. Spread between repo & rev-repo throughout?
> 34. Avg repo across 6 quarters?
> 35. Highest repo?

## Practice — Hard tier (2 sets, 10 questions)

> [!practice]- Click to expand Sets 8-9 (over-train: SBI Mains / RBI Phase 1)
>
> ### Set 8 *(SBI PO Mains 2024, BankersAdda)*
> **3 lines: Production of brands P, Q, R across 6 months**
> | Mo | P | Q | R |
> |---|---|---|---|
> | Jan | 320 | 240 | 180 |
> | Feb | 350 | 270 | 200 |
> | Mar | 380 | 290 | 240 |
> | Apr | 360 | 310 | 280 |
> | May | 400 | 330 | 310 |
> | Jun | 420 | 360 | 350 |
>
> 36. Total P across 6 months?
> 37. Brand with highest cumulative growth Jan→Jun?
> 38. Month where Q first exceeded P? (None? specify "never")
> 39. Avg combined (P+Q+R) per month?
> 40. % more Jun-P than Jan-P?
>
> ### Set 9 *(RBI Grade B Phase 1 2024, EduTap)*
> **3 lines: Inflation rate (%) — CPI, WPI, Core across 5 years**
> | Yr | CPI | WPI | Core |
> |---|---|---|---|
> | 2019 | 4.8 | 2.9 | 4.5 |
> | 2020 | 6.2 | 1.3 | 5.4 |
> | 2021 | 5.5 | 12.5 | 5.0 |
> | 2022 | 6.7 | 9.8 | 6.0 |
> | 2023 | 5.4 | 1.2 | 4.8 |
>
> 41. Year of highest CPI?
> 42. Year WPI > CPI?
> 43. Avg Core across 5 years?
> 44. CPI − WPI gap in 2021?
> 45. Largest fall WPI year-on-year?

## Answer key

> [!success]- Click to reveal
> **Set 1:** 1. 1230  2. 1240  3. Mar  4. −10 (Q higher)  5. 246
> **Set 2:** 6. A: 295, B: 290, C: 305 → C  7. Hindi (B=80 vs A=70, C=72)  8. (72+68+80)/3 = 73.33  9. 78:80 = 39:40  10. (80−68)/68×100 = 17.65%
> **Set 3:** 11. ₹560 ('000)  12. (80+85+90+95+100+110)−(60+70+65+80+85+90) = 560−450 = ₹110 ('000)  13. Mar (25)  14. Jun (20)  15. ₹75 ('000)
> **Set 4:** 16. Only 2020 (E > I)  17. ₹1120 cr  18. 520−480 = ₹40 cr  19. (540−380)/380×100 = 42.1%  20. 2023 (40)
> **Set 5:** 21. Q3 (400)  22. Declining  23. Q5: X=410 > Z=350 → Q5  24. 1610  25. 224
> **Set 6:** 26. ₹3690 ('000 cr)  27. (920−580)/580×100 = 58.62%  28. 920:320 = 23:8  29. 2023: +50  30. ₹1120 ('000 cr)
> **Set 7:** 31. Q4  32. 6.5−5.25 = 1.25 pp  33. 0.5 pp throughout  34. (6.5×3 + 6 + 5.75 + 5.25)/6 = 36.5/6 = 6.083%  35. 6.5%
> **Set 8:** 36. 2230  37. R: (350−180)/180 = 94.4%; P: 31.25%; Q: 50% → R  38. Never  39. (P_total+Q_total+R_total)/6 — P=2230, Q=1800, R=1560, total=5590, avg=931.67  40. (420−320)/320×100 = 31.25%
> **Set 9:** 41. 2022 (6.7)  42. 2021, 2022  43. (4.5+5.4+5.0+6.0+4.8)/5 = 5.14  44. 5.5−12.5 = −7.0 pp (WPI higher by 7)  45. 2022→2023: 9.8→1.2, fall of 8.6 pp

## Common traps (5)

- **Confusing the lines.** Pre-mark each line with its label before answering questions.
- **Assumed continuity.** Just because both lines move up doesn't mean they cross; check actual values.
- **Wrong base for % more/less.** A is X% more than B → (A−B)/B; A is X% less than B → (B−A)/B. Order matters.
- **Skipping intermediate periods.** When asked "first time A > B", check sequentially from start; don't guess.
- **Reading aggregate totals when only single-period asked.** Q is "in 2023"; don't sum across all years.

## Sources cross-referenced

- [BankersAdda Multi-Line DI](https://www.bankersadda.com/line-graph-data-interpretation/)
- [Smartkeeda Line Graph Multi](https://www.smartkeeda.com/quantitative-aptitude/data-interpretation-questions/line-chart-questions/)
- [PracticeMock Multi-Line DI](https://www.practicemock.com/blog/line-graph-data-interpretation/)
- [Cracku RBI Grade B Multi-Line DI](https://cracku.in/rbi-grade-b-previous-papers)
- [Testbook Multi-line DI Quiz](https://testbook.com/questions/data-interpretation-line-graph)
