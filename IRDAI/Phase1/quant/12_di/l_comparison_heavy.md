---
topic: data_interpretation
subtype: comparison_heavy
priority: medium
status: not_started
last_session: 
total_attempted: 0
correct_count: 0
avg_time_seconds: 
created: 2026-05-10
---

# Comparison-Heavy DI (Tabular + Ratios)

> **Parent:** [[_index|Data Interpretation]] | **Time target:** ~75-100 sec/problem after set setup
> **Frequency:** ~8% of DI questions in IBPS PO + SBI PO + IRDAI 2022-2025
> **Difficulty:** Easy → Moderate → Hard

## Status checklist
- [ ] Concept read
- [ ] 5 worked example sets solved
- [ ] Easy tier (3 sets, 15 problems) — Score: __ / 15
- [ ] Moderate tier (4 sets, 20 problems) — Score: __ / 20
- [ ] Hard tier (2 sets, 10 problems) — Score: __ / 10
- [ ] **Subtype mastered** (40/45 correct)

## The shortcut

**Comparison-heavy DI = tabular DI where ALL questions ask for ratios/comparisons** (rather than absolute values). Common in IBPS PO Mains. Variations: "what's the ratio of X:Y", "by what % is A more/less than B", "find the average of N entities".

**Killer routine:**
1. **Don't compute everything.** For a ratio Q, only the two relevant cells matter.
2. **Cancel before multiplying.** 280:420 → 2:3 (after dividing by 140). Saves 5 seconds per ratio.
3. **For % comparison:** master the formula direction.
   - "A is X% MORE than B" → X = (A−B)/B × 100
   - "A is X% LESS than B" → X = (B−A)/B × 100
   - "A is X% OF B" → X = A/B × 100
4. **For "average of N entities":** sum, divide. Don't worry about clean numbers.

**Speed tactics for ratios:**
- 50:25 = 2:1 (just halve)
- 60:40 = 3:2
- 720:480 = 3:2 (find GCD = 240)
- 558:280 (IRDAI 2024) ≈ 559:280 → 8:4 → 2:1 (close enough?). Actually 558/280 = 1.99 → ~2:1. For exact: GCD(558, 280) = 2 → 279:140.
- When answer choices are simple ratios, eyeball the ratio first.

**For "what % of total" Qs:**
- A = part. Total = whole. (A/total) × 100 = %.
- Total often isn't given explicitly — sum the row/column.

**Why it works:** Comparison Qs reduce to two-cell arithmetic. Skip the rest.

## Worked example sets (5)

> [!example] Set 1 (Moderate) — IRDAI 2024 PYQ-style
> **Bar: Tennis & Badminton sold by 5 sellers** (units)
> | Seller | Tennis | Badminton |
> |---|---|---|
> | A | 560 | 280 |
> | B | 480 | 320 |
> | C | 320 | 300 |
> | D | 400 | 280 |
> | E | 340 | 200 |
>
> **Q1.** Ratio of total Tennis (A+B+C) to total Badminton (C+D+E)?
> Solution: (560+480+320):(300+280+200) = 1360:780 = **68:39**.
>
> **Q2.** Tennis A is what % more/less than Badminton (A+C)?
> Solution: 560 vs (280+300) = 580. (560−580)/580 × 100 ≈ −3.45% → **3.44% less**.
>
> **Q3.** Avg Tennis per seller?
> Solution: (560+480+320+400+340)/5 = 2100/5 = **420**.
>
> **Q4.** Ratio Tennis:Badminton at A?
> Solution: 560:280 = **2:1**.
>
> **Q5.** Compare total tennis vs total badminton — % more?
> Solution: Total T = 2100; total B = 1380. (2100−1380)/1380 × 100 ≈ **52.17%**.

> [!example] Set 2 (Easy)
> **Table: Sales (units) of 4 brands across 3 cities**
> | Brand | Mum | Del | Kol |
> |---|---|---|---|
> | A | 240 | 280 | 180 |
> | B | 360 | 320 | 240 |
> | C | 180 | 240 | 200 |
> | D | 280 | 220 | 320 |
>
> **Q1.** Ratio total Mum sales : total Del sales? Solution: 1060:1060 = **1:1**.
> **Q2.** A's Mum is what % of A's total? Solution: 240/700 × 100 = **34.29%**.
> **Q3.** Brand with highest annual? Solution: A=700, B=920, C=620, D=820. **B (920)**.
> **Q4.** Ratio B:D total? Solution: 920:820 = **46:41**.
> **Q5.** Avg sales of A across cities? Solution: 700/3 = **233.33**.

> [!example] Set 3 (Moderate)
> **Table: Sales (₹ cr) of 5 cos**
> | Co | 2022 | 2023 |
> |---|---|---|
> | A | 240 | 280 |
> | B | 180 | 220 |
> | C | 320 | 360 |
> | D | 200 | 240 |
> | E | 150 | 200 |
>
> **Q1.** Highest YoY growth %? Solution: A=16.7%; B=22.2%; C=12.5%; D=20%; E=33.3%. **E (33.3%)**.
> **Q2.** Total 2022 sales? Solution: **1090**.
> **Q3.** Co. with biggest absolute jump? Solution: A=40; B=40; C=40; D=40; E=50. **E (50)**.
> **Q4.** Ratio C:E in 2023? Solution: 360:200 = **9:5**.
> **Q5.** Avg 2023 sales? Solution: 1300/5 = **260**.

> [!example] Set 4 (Moderate)
> **Table: Marks of 3 students across 5 subjects (out of 100)**
> | Sub | A | B | C |
> |---|---|---|---|
> | M | 75 | 65 | 80 |
> | S | 80 | 75 | 70 |
> | E | 70 | 80 | 75 |
> | H | 65 | 70 | 80 |
> | SS | 75 | 78 | 72 |
>
> **Q1.** Total A? Solution: 365.
> **Q2.** % more is A's M than B's M? Solution: (75−65)/65 × 100 = **15.38%**.
> **Q3.** C ranks how among 3 in total? Solution: A=365, B=368, C=377. C ranks **1st**.
> **Q4.** Ratio A's E : C's E? Solution: 70:75 = **14:15**.
> **Q5.** Avg of all 3 in SS? Solution: (75+78+72)/3 = **75**.

> [!example] Set 5 (Hard)
> **Table: Population (lakh) of 5 cities and household income (₹ '000) avg**
> | City | Pop | Avg Income |
> |---|---|---|
> | C1 | 24 | 18 |
> | C2 | 18 | 25 |
> | C3 | 30 | 20 |
> | C4 | 22 | 22 |
> | C5 | 15 | 28 |
>
> **Q1.** Total income across all cities (₹ cr)?
> Solution: Each city: pop × income (lakh × ₹'000) gives ₹crore (since 1 lakh × ₹1 = ₹1 lakh, × 1000 = ₹1 cr).
> 24×18 = 432; 18×25 = 450; 30×20 = 600; 22×22 = 484; 15×28 = 420. Total = **₹2386 cr**.
>
> **Q2.** City with highest GDP (per-capita × pop)? Solution: 432, 450, 600, 484, 420 → **C3 (₹600 cr)**.
>
> **Q3.** Ratio C2:C5 income totals? Solution: 450:420 = **15:14**.
>
> **Q4.** % more is C3's GDP than C5's? Solution: (600−420)/420 × 100 ≈ **42.86%**.
>
> **Q5.** Population-weighted avg income across all cities? Solution: 2386 cr / 109 lakh = ₹2386 / 109 = ₹21.89 ('000) = **₹21,890**.

## Practice — Easy tier (3 sets, 15 questions)

> [!practice]- Click to expand Sets 1-3
>
> ### Set 1 *(IBPS PO 2023, BankersAdda)*
> **Table: Books published by 5 publishers across 2 categories**
> | Pub | Fiction | Non-Fic |
> |---|---|---|
> | A | 320 | 180 |
> | B | 250 | 200 |
> | C | 380 | 240 |
> | D | 290 | 220 |
> | E | 200 | 150 |
>
> 1. Ratio Fic:Non-Fic at C?
> 2. Total Fiction across all?
> 3. % more Fic than Non-Fic at A?
> 4. Avg Fiction per publisher?
> 5. Largest publisher (total)?
>
> ### Set 2 *(IBPS Clerk Mains 2024, Adda247)*
> **Table: Goals scored in 5 matches by 3 teams**
> | Match | T1 | T2 | T3 |
> |---|---|---|---|
> | M1 | 3 | 2 | 1 |
> | M2 | 1 | 4 | 2 |
> | M3 | 2 | 3 | 0 |
> | M4 | 4 | 1 | 3 |
> | M5 | 0 | 2 | 4 |
>
> 6. Total goals T1?
> 7. Match with most goals?
> 8. Ratio T1:T3 totals?
> 9. % more T2 than T3 total?
> 10. Avg goals per match?
>
> ### Set 3 *(SBI PO Prelims 2023, PracticeMock)*
> **Table: Investment (₹ lakh) by 4 investors in 5 stocks**
> | Stock | I1 | I2 | I3 | I4 |
> |---|---|---|---|---|
> | A | 25 | 30 | 20 | 35 |
> | B | 40 | 35 | 45 | 25 |
> | C | 30 | 25 | 40 | 30 |
> | D | 45 | 40 | 30 | 50 |
> | E | 20 | 30 | 35 | 25 |
>
> 11. Total I1?
> 12. % I3 of total Stock C?
> 13. Ratio I4:I2 totals?
> 14. Most invested stock?
> 15. Avg per investor in Stock B?

## Practice — Moderate tier (4 sets, 20 questions)

> [!practice]- Click to expand Sets 4-7
>
> ### Set 4 *(IRDAI 2024 Phase 1, EduTap recollected — Tennis/Badminton)*
> **Bar: Tennis/Badminton** A=560/280, B=480/320, C=320/300, D=400/280, E=340/200
>
> 16. Ratio T(A+B+C) : B(C+D+E)?
> 17. % less A_Tennis than (A+C) Badminton?
> 18. % more total Tennis than total Badminton?
> 19. Ratio Tennis at A : Badminton at A?
> 20. Avg Tennis per seller?
>
> ### Set 5 *(IBPS PO Mains 2023, BankersAdda)*
> **Table: Production (units) of 4 plants across 3 years**
> | Plant | 2021 | 2022 | 2023 |
> |---|---|---|---|
> | P1 | 4500 | 5200 | 6000 |
> | P2 | 3800 | 4400 | 5100 |
> | P3 | 5000 | 5500 | 5800 |
> | P4 | 4200 | 4800 | 5500 |
>
> 21. % growth P1 2021→2023?
> 22. Total 2022 production?
> 23. Plant with highest YoY growth in 2023?
> 24. Ratio P1:P3 in 2021?
> 25. Avg P2 across 3 years?
>
> ### Set 6 *(SBI PO Mains 2024, Smartkeeda)*
> **Table: Marks (out of 200) of 5 students in 4 sections**
> | Stu | Q | R | S | T |
> |---|---|---|---|---|
> | A | 120 | 140 | 130 | 150 |
> | B | 100 | 130 | 140 | 120 |
> | C | 150 | 145 | 135 | 160 |
> | D | 130 | 120 | 150 | 140 |
> | E | 140 | 150 | 135 | 145 |
>
> 26. Highest scorer overall?
> 27. % A's Q of A's total?
> 28. Ratio C:D total?
> 29. Avg in section R?
> 30. Top 2 vs bottom 2 by aggregate?
>
> ### Set 7 *(RBI Grade B 2023, Cracku)*
> **Table: Income (₹ lakh) of 5 households across 4 quarters**
> | HH | Q1 | Q2 | Q3 | Q4 |
> |---|---|---|---|---|
> | H1 | 5 | 6 | 7 | 8 |
> | H2 | 8 | 9 | 10 | 11 |
> | H3 | 6 | 7 | 8 | 9 |
> | H4 | 4 | 5 | 6 | 7 |
> | H5 | 7 | 8 | 9 | 10 |
>
> 31. Total annual income H2?
> 32. % growth H1 Q1→Q4?
> 33. HH with highest annual?
> 34. Ratio Q4 total : Q1 total?
> 35. Avg Q3 across all HH?

## Practice — Hard tier (2 sets, 10 questions)

> [!practice]- Click to expand Sets 8-9 (over-train: SBI Mains / RBI Phase 1)
>
> ### Set 8 *(SBI PO Mains 2024, BankersAdda)*
> **Table: Loans (₹ cr) by 5 banks across 4 segments + default %**
> | Bk | Home | Auto | Personal | Edu | Default % |
> |---|---|---|---|---|---|
> | A | 1200 | 600 | 400 | 200 | 5% |
> | B | 1500 | 800 | 500 | 300 | 6% |
> | C | 900 | 500 | 350 | 150 | 4% |
> | D | 1100 | 700 | 450 | 250 | 5.5% |
> | E | 1000 | 550 | 400 | 200 | 4.5% |
>
> 36. Total loan portfolio across all banks?
> 37. Bank with highest absolute default?
> 38. Ratio total Home : total Auto?
> 39. % more total Home than total Personal?
> 40. Avg portfolio per bank?
>
> ### Set 9 *(RBI Grade B Phase 1 2024, EduTap)*
> **Table: Population & GDP per capita across 5 states**
> | State | Pop (cr) | GDP/cap (₹ '000) | Growth % |
> |---|---|---|---|
> | S1 | 12 | 240 | 7.5% |
> | S2 | 18 | 180 | 6.8% |
> | S3 | 8 | 320 | 8.2% |
> | S4 | 15 | 200 | 7.0% |
> | S5 | 10 | 280 | 9.0% |
>
> 41. Total state GDP S1 (₹ '000 cr)?
> 42. State with largest absolute GDP?
> 43. Avg per-capita across all states?
> 44. Population-weighted avg GDP/cap?
> 45. Ratio S3 GDP : S5 GDP?

## Answer key

> [!success]- Click to reveal
> **Set 1:** 1. 380:240 = 19:12  2. 320+250+380+290+200 = 1440  3. (320−180)/180×100 = 77.78%  4. 288  5. C: 620
> **Set 2:** 6. 10  7. M4: 8  8. 10:10 = 1:1  9. T2=12, T3=10. (12−10)/10×100 = 20%  10. (10+12+10)/15 = 32/15 ≈ 2.13
> **Set 3:** 11. 25+40+30+45+20 = 160  12. Stock C total = 30+25+40+30 = 125; I3 = 40 → 32%  13. (35+25+30+50+25):(30+35+25+40+30) = 165:160 = 33:32  14. D: 165 (largest)  15. (40+35+45+25)/4 = 36.25
> **Set 4:** 16. 1360:780 = 68:39  17. (560 vs 580): 3.44% less  18. (2100−1380)/1380×100 = 52.17%  19. 2:1  20. 420
> **Set 5:** 21. (6000−4500)/4500×100 = 33.33%  22. 19,900  23. P2: 700/4400 = 15.9%; P1: 800/5200 = 15.4%; P4: 700/4800 = 14.6%; P3: 300/5500 = 5.5% — **P2**  24. 4500:5000 = 9:10  25. 4433
> **Set 6:** 26. C: 590; E: 570; A: 540; D: 540; B: 490 — **C**  27. 120/540×100 = 22.22%  28. 590:540 = 59:54  29. (140+130+145+120+150)/5 = 137  30. C+E = 1160; B+D = 1030; diff = 130
> **Set 7:** 31. 38  32. (8−5)/5×100 = 60%  33. H2 (38)  34. (8+11+9+7+10):(5+8+6+4+7) = 45:30 = 3:2  35. (7+10+8+6+9)/5 = 8
> **Set 8:** 36. (2400+3100+1900+2500+2150) = 12,050  37. B: 3100×6% = 186 (largest)  38. Total Home = 5700, Auto = 3150 → 5700:3150 = 38:21  39. Home 5700, Personal 2100 → (5700−2100)/2100×100 = 171.43%  40. 12,050/5 = 2410
> **Set 9:** 41. 12 × 240 = 2880  42. S1: 2880, S2: 3240, S3: 2560, S4: 3000, S5: 2800 — **S2 (3240)**  43. (240+180+320+200+280)/5 = 244 ('000)  44. (12×240+18×180+8×320+15×200+10×280)/63 = (2880+3240+2560+3000+2800)/63 = 14,480/63 ≈ ₹229.84 ('000) i.e. ₹229,840  45. 2560:2800 = 32:35

## Common traps (5)

- **Computing whole table when 2 cells suffice.** Identify cells, compute only those.
- **% more vs % less direction.** Always check denominator.
- **Mixing units across years/cities.** ₹ cr vs ₹ lakh — be vigilant.
- **Forgetting to GCD-reduce ratios.** Answer choices are usually simplified.
- **Population-weighted vs simple average confusion.** Per-capita × pop = total. Total/total pop = weighted avg.

## Sources cross-referenced

- IRDAI Grade A 2024 Phase 1 (EduTap recollected, Q5-7 ratio Qs in Tennis/Badminton bar)
- [BankersAdda Comparison DI](https://www.bankersadda.com/data-interpretation-questions-for-bank-exams/)
- [Smartkeeda Ratio-Heavy DI](https://www.smartkeeda.com/quantitative-aptitude/data-interpretation-questions/)
- [PracticeMock Comparison DI](https://www.practicemock.com/blog/data-interpretation-questions/)
- [Cracku RBI Grade B Tabular Comparison](https://cracku.in/rbi-grade-b-previous-papers)
