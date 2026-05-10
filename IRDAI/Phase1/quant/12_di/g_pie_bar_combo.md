---
topic: data_interpretation
subtype: pie_bar_combo
priority: high
status: not_started
last_session: 
total_attempted: 0
correct_count: 0
avg_time_seconds: 
created: 2026-05-10
---

# Pie + Bar Combo DI

> **Parent:** [[_index|Data Interpretation]] | **Time target:** ~75-100 sec/problem after set setup
> **Frequency:** ~10% of DI questions in IBPS PO + SBI PO + IRDAI 2022-2025 (IRDAI signature multi-format)
> **Difficulty:** Easy → Moderate → Hard

## Status checklist
- [ ] Concept read
- [ ] 5 worked example sets solved
- [ ] Easy tier (3 sets, 15 problems) — Score: __ / 15
- [ ] Moderate tier (4 sets, 20 problems) — Score: __ / 20
- [ ] Hard tier (2 sets, 10 problems) — Score: __ / 10
- [ ] **Subtype mastered** (40/45 correct)

## The shortcut

**Pie + Bar combo = pie shows distribution of total, bar shows complementary breakdown.** Two flavours:
1. **Pie = % of total category, Bar = absolute sub-counts** (e.g., Pie: % of employees per company; Bar: female employees count per company → male = pie value − bar value).
2. **Pie = % share by region; Bar = sub-product within each region** (e.g., total sales pie + product mix bar).

**Killer routine:**
1. **Identify the link between pie and bar.** What's the bridge formula? Often the note says "Total = Pie value × Total" and "Bar = sub-population", and "Other sub-population = Pie value − Bar value".
2. **Compute pie sector values FIRST** if total is given (one row of arithmetic).
3. **Cross-reference bar to pie** for sub-population computations.
4. **Beware: questions may invert.** Sometimes asks "what's pie sector based on bar info" — work backwards.

**IRDAI 2023 P/Q/R/S/T set is the prototype:**
- Pie: % of employees in each co. (P=19%, Q=22%, etc.) of Total = 3500
- Bar/table: reviewer count per co. (325, 382, etc.)
- Researcher count = (Pie %) × Total − Reviewer count

**Approximation tactics:**
- Pie sectors usually clean % (15, 20, 25, 33). Bar values are absolute.
- Side info adds another layer (salary ratios, gender splits) — handle one layer at a time.

**Why it works:** Combo DI is just two single-format DIs sharing a key. Solve each independently, then chain.

## Worked example sets (5)

> [!example] Set 1 (Moderate) — IRDAI 2023 PYQ-style
> **Pie: Total employees = 3500 across 5 cos**
> P=19%, Q=22%, R=21%, S=23%, T=15%
>
> **Bar (Reviewers count per co.):**
> P=325, Q=382, R=370, S=395, T=260
>
> **Note: Each co.'s employees = Researchers + Reviewers**
>
> **Q1.** Researchers in P? Solution: P_total = 19% × 3500 = 665. P_reviewers = 325. P_researchers = **665 − 325 = 340**.
>
> **Q2.** Total researchers across 5 cos? Solution: Total emp = 3500. Total reviewers = 1732 (sum). Total researchers = **3500 − 1732 = 1768**.
>
> **Q3.** Ratio researchers : reviewers (5 cos)? Solution: 1768 : 1732. Divide by 4 → **442:433**.
>
> **Q4.** Co with min researchers? Solution: P=340; Q=388; R=735−370=365; wait let me recompute: Q_total = 22%×3500 = 770; Q_researchers = 770−382 = 388. R_total = 735, R_res = 735−370 = 365. S_total = 805, S_res = 805−395 = 410. T_total = 525, T_res = 525−260 = 265. Min = **T (265)**.
>
> **Q5.** Co. ranked 4th in ascending order of reviewers? Solution: 260, 325, 370, 382, 395 → 4th = **382 = Q**.

> [!example] Set 2 (Easy)
> **Pie: Sales of TVs = 4000 units across 5 brands**
> A=20%, B=25%, C=18%, D=22%, E=15%
>
> **Bar (units sold to males per brand):** A=300, B=480, C=240, D=400, E=320
>
> **Q1.** Total A units? Solution: 20% × 4000 = **800**.
> **Q2.** A units sold to females? Solution: 800 − 300 = **500**.
> **Q3.** % female of B's total? Solution: B_total = 25%×4000=1000; female = 1000−480 = 520; % = 52%.
> **Q4.** Brand with highest female %? Solution: A: 62.5%; B: 52%; C: 720−240=480 → 480/720=66.7%; D: 880−400=480 → 480/880=54.5%; E: 600−320=280 → 280/600=46.7% — **C (66.7%)**.
> **Q5.** Total female sales across all? Solution: 500+520+480+480+280 = **2260**.

> [!example] Set 3 (Moderate)
> **Pie: Annual budget = ₹6000 cr across 5 ministries**
> Edu=22%, Health=18%, Defense=25%, Infra=20%, Welfare=15%
>
> **Bar (₹ cr spent on Salaries per ministry):** Edu=540, Health=380, Def=850, Infra=240, Welfare=180
>
> **Q1.** Edu non-salary spend? Solution: Edu_total = 22%×6000 = 1320. Non-sal = 1320 − 540 = **₹780 cr**.
> **Q2.** % salary of total Defense? Solution: Def_total = 25%×6000=1500; sal % = 850/1500 × 100 = **56.67%**.
> **Q3.** Total non-salary across all? Solution: Total budget = 6000; total sal = 540+380+850+240+180 = 2190; non-sal = **₹3810 cr**.
> **Q4.** Ratio Health-salary : Welfare-salary? Solution: 380:180 = **19:9**.
> **Q5.** Ministry with highest non-salary as % of own budget? Solution: Edu: 780/1320 = 59.09%; Health: 1080−380=700 → 700/1080=64.81%; Def: 650/1500=43.33%; Infra: 1200−240=960 → 960/1200=80%; Welfare: 900−180=720 → 720/900=80%. **Infra & Welfare tie at 80%**.

> [!example] Set 4 (Moderate)
> **Pie: Stock portfolio = ₹50 lakh across 5 sectors**
> IT=30%, Finance=25%, Pharma=15%, FMCG=18%, Auto=12%
>
> **Bar (% return per sector in 2023):** IT=12%, Fin=8%, Phar=15%, FMCG=10%, Auto=18%
>
> **Q1.** Absolute return on IT holdings? Solution: 30%×50L = ₹15L. Return = 12% × 15L = **₹1.8L**.
> **Q2.** Total portfolio return ₹? Solution: (0.3×0.12 + 0.25×0.08 + 0.15×0.15 + 0.18×0.10 + 0.12×0.18) × 50L = (0.036+0.02+0.0225+0.018+0.0216) × 50L = 0.1181 × 50L = **₹5.905L** ≈ ₹5.9L.
> **Q3.** Sector with highest absolute return ₹? Solution: IT 1.8L; Fin 1L; Phar 1.125L; FMCG 0.9L; Auto 1.08L → **IT**.
> **Q4.** Combined Pharma + Auto absolute return? Solution: 1.125 + 1.08 = **₹2.205L**.
> **Q5.** Overall portfolio return %? Solution: 11.81% (or 5.905/50 × 100).

> [!example] Set 5 (Hard) — multi-layer cross-reference
> **Pie: Total cars produced = 80,000 by 5 plants**
> P1=24%, P2=18%, P3=22%, P4=20%, P5=16%
>
> **Bar (% defective per plant):** P1=4%, P2=6%, P3=3%, P4=5%, P5=2%
>
> **Side info: defective resold at ₹50k each (50% recovery).**
>
> **Q1.** Total defective cars? Solution: (24×4+18×6+22×3+20×5+16×2)% × 80,000 = (96+108+66+100+32)/100 × 80,000 = 4.02% × 80,000 = **3216**.
>
> **Q2.** Plant with highest defective absolute? Solution: P1: 19200×4% = 768; P2: 14400×6% = 864; P3: 17600×3% = 528; P4: 16000×5% = 800; P5: 12800×2% = 256. **P2 (864)**.
>
> **Q3.** Total recovery from defective resale? Solution: 3216 × ₹50k × 50% = 3216 × 25,000 = **₹8.04 cr**.
>
> **Q4.** Ratio of P3's good cars : P5's good cars? Solution: P3 good = 17600×97% = 17072; P5 good = 12800×98% = 12544. Ratio ≈ 17072:12544 ≈ **1361:1000**.
>
> **Q5.** % of total production that's defective? Solution: 3216/80000 × 100 = **4.02%**.

## Practice — Easy tier (3 sets, 15 questions)

> [!practice]- Click to expand Sets 1-3
>
> ### Set 1 *(IBPS PO 2023, BankersAdda)*
> **Pie: Books = 6000 across 5 categories**
> Fic=24%, NonFic=20%, Sci=18%, Hist=22%, Other=16%
>
> **Bar (₹ revenue per book per category, ₹):** Fic=300, NF=400, Sci=500, Hist=350, Other=250
>
> 1. Number of Sci books?
> 2. Revenue from Fic category?
> 3. Highest revenue category?
> 4. Total revenue all categories?
> 5. Ratio Hist books : Other books?
>
> ### Set 2 *(SBI PO Prelims 2023, PracticeMock)*
> **Pie: Total students = 2400 across 4 streams**
> Sci=30%, Comm=25%, Arts=20%, Eng=25%
>
> **Bar (girls count per stream):** Sci=300, Comm=280, Arts=200, Eng=180
>
> 6. Boys in Sci?
> 7. Total girls?
> 8. Stream with highest girl %?
> 9. Total boys?
> 10. % girls of total?
>
> ### Set 3 *(IBPS Clerk Mains 2024, Adda247)*
> **Pie: Sales of brand X = ₹1000 cr across 5 zones**
> N=22%, S=28%, E=18%, W=20%, NE=12%
>
> **Bar (% online of zone sales):** N=15%, S=20%, E=25%, W=18%, NE=30%
>
> 11. Online sales in N (₹)?
> 12. Total online sales?
> 13. Zone with highest online absolute?
> 14. Offline sales in W?
> 15. Ratio online S : online E?

## Practice — Moderate tier (4 sets, 20 questions)

> [!practice]- Click to expand Sets 4-7
>
> ### Set 4 *(IRDAI 2023 Phase 1, EduTap recollected)*
> **Pie: Total employees = 3500**, P=19%, Q=22%, R=21%, S=23%, T=15%
> **Table (Reviewers):** P=325, Q=382, R=370, S=395, T=260
>
> 16. R researchers?
> 17. Co. with most researchers?
> 18. Difference between max-reviewer and min-reviewer co.?
> 19. Ratio Q researchers : R researchers?
> 20. Total employees in P, Q, R combined?
>
> ### Set 5 *(IBPS PO Mains 2023, BankersAdda)*
> **Pie: Loans disbursed = ₹8000 cr across 5 banks**
> SBI=28%, HDFC=22%, ICICI=18%, Axis=15%, BOB=17%
>
> **Bar (% defaulted per bank):** SBI=6%, HDFC=4%, ICICI=5%, Axis=3.5%, BOB=4.5%
>
> 21. SBI default amount?
> 22. Total default across banks?
> 23. Bank with smallest default?
> 24. Ratio HDFC default : Axis default?
> 25. % of total loans that defaulted?
>
> ### Set 6 *(SBI PO Mains 2024, Smartkeeda)*
> **Pie: Total products sold = 4500 by 5 stores**
> S1=18%, S2=22%, S3=25%, S4=20%, S5=15%
>
> **Bar (% sold online per store):** S1=40%, S2=30%, S3=50%, S4=35%, S5=60%
>
> 26. Total online sales?
> 27. Store with highest absolute online?
> 28. Offline sales in S2?
> 29. % of all sales that were online?
> 30. Ratio S1 online : S5 online?
>
> ### Set 7 *(RBI Grade B 2023, Cracku)*
> **Pie: Crops cultivated = 2000 ha across 5 districts**
> D1=24%, D2=18%, D3=22%, D4=20%, D5=16%
>
> **Bar (yield per ha in tonnes):** D1=4.5, D2=3.8, D3=5.2, D4=4.0, D5=3.5
>
> 31. Total D1 produce (tonnes)?
> 32. Highest produce district (absolute)?
> 33. Ratio D3 produce : D5 produce?
> 34. Total crop produce all districts?
> 35. Avg yield across all hectares?

## Practice — Hard tier (2 sets, 10 questions)

> [!practice]- Click to expand Sets 8-9 (over-train: SBI Mains / RBI Phase 1)
>
> ### Set 8 *(SBI PO Mains 2024, BankersAdda)*
> **Pie: Total revenue = ₹4500 cr by 5 cos**
> A=24%, B=18%, C=22%, D=20%, E=16%
>
> **Bar (operating margin %):** A=18%, B=22%, C=15%, D=20%, E=25%
>
> **Side: Tax rate = 30% on operating profit**
>
> 36. Op profit of Co A?
> 37. Co with highest absolute op profit?
> 38. Total tax across all cos?
> 39. Net profit (after tax) Co E?
> 40. Ratio op profit C : op profit D?
>
> ### Set 9 *(RBI Grade B Phase 1 2024, EduTap)*
> **Pie: Insurance premium = ₹12,000 cr across 5 product lines**
> Life=35%, Health=20%, Auto=18%, Property=15%, Other=12%
>
> **Bar (claim ratio %):** Life=72%, Health=88%, Auto=65%, Prop=55%, Other=45%
>
> **Side: Underwriting profit = Premium − Claims (no other costs)**
>
> 41. Premium from Life?
> 42. Total claims paid across all?
> 43. Underwriting profit/loss for Health?
> 44. Most profitable line (UWL)?
> 45. Total UWP across all?

## Answer key

> [!success]- Click to reveal
> **Set 1:** 1. 18%×6000 = 1080  2. 24%×6000×₹300 = 1440×300 = ₹4,32,000  3. NF: 1200×400=4,80,000 (highest); Sci: 1080×500=5,40,000 — actually Sci  4. Sum: 1440×300+1200×400+1080×500+1320×350+960×250 = 4,32,000+4,80,000+5,40,000+4,62,000+2,40,000 = ₹21,54,000  5. 1320:960 = 11:8
> **Set 2:** 6. 30%×2400 = 720; boys = 720−300 = 420  7. 300+280+200+180 = 960  8. Sci 300/720=41.67%; Comm 280/600=46.67%; Arts 200/480=41.67%; Eng 180/600=30% — **Comm (46.67%)**  9. 2400−960 = 1440  10. 960/2400×100 = 40%
> **Set 3:** 11. 22%×1000×15% = 220×0.15 = ₹33 cr  12. (22×15+28×20+18×25+20×18+12×30)/10000 ×1000 = (330+560+450+360+360)/10000×1000 = 2060/10000×1000 = ₹206 cr  13. S: ₹56 cr (highest)  14. 200×0.82 = ₹164 cr  15. 56:45
> **Set 4:** 16. 21%×3500−370 = 735−370 = 365  17. S (410)  18. S 395 − T 260 = 135  19. 388:365  20. (19+22+21)%×3500 = 62%×3500 = 2170
> **Set 5:** 21. 28%×8000×6% = 2240×0.06 = ₹134.4 cr  22. (28×6+22×4+18×5+15×3.5+17×4.5)/100% ×8000/100 = (168+88+90+52.5+76.5)/10000×8000 = 475/10000×8000 = ₹380 cr  23. Axis: 15%×8000×3.5% = 1200×0.035 = ₹42 cr  24. (22×4):(15×3.5) = 88:52.5 = 176:105 = 16:9.55 — exactly 88/52.5 = 1.676 → 1056:630 → 176:105  25. 380/8000×100 = 4.75%
> **Set 6:** 26. (18×40+22×30+25×50+20×35+15×60)/10000×4500 = (720+660+1250+700+900)/10000×4500 = 4230/10000×4500 = 1903.5  27. S3: 25%×4500×50% = 1125×0.5 = 562.5  28. 22%×4500×70% = 990×0.7 = 693  29. 1903.5/4500×100 = 42.3%  30. (18×40):(15×60) = 720:900 = 4:5
> **Set 7:** 31. 24%×2000×4.5 = 480×4.5 = 2160 t  32. D3: 22%×2000×5.2 = 440×5.2 = 2288 (highest)  33. (22×5.2):(16×3.5) = 114.4:56 = 286:140 = 143:70 = 2.04:1  34. (24×4.5+18×3.8+22×5.2+20×4+16×3.5)/100×2000 = (108+68.4+114.4+80+56)/100×2000 = 426.8/100×2000 = 8536 t  35. 8536/2000 = 4.268 t/ha
> **Set 8:** 36. 24%×4500×18% = 1080×0.18 = ₹194.4 cr  37. A 194.4; B 18%×4500×22%=178.2; C 22%×4500×15%=148.5; D 20%×4500×20%=180; E 16%×4500×25%=180. **A (194.4)**  38. (194.4+178.2+148.5+180+180)×0.30 = 881.1×0.3 = ₹264.33 cr  39. 180×0.7 = ₹126 cr  40. 148.5:180 = 33:40
> **Set 9:** 41. 35%×12000 = ₹4200 cr  42. (35×72+20×88+18×65+15×55+12×45)/10000 ×12000 = (2520+1760+1170+825+540)/10000×12000 = 6815/10000×12000 = ₹8178 cr  43. Health prem = 20%×12000 = 2400; claims = 2400×88% = 2112; UWP = 2400−2112 = ₹288 cr  44. UWL by line: Life: 4200×28%=1176; Hlth: 288; Auto: 18%×12000×35%=2160×0.35=756; Prop: 1800×0.45=810; Other: 1440×0.55=792 — **Life (₹1176 cr)**  45. 12000−8178 = ₹3822 cr

## Common traps (5)

- **Pie has total in one place, bar values are absolute** — don't apply % to bar values.
- **Researcher = Pie value − Reviewer**, not Pie value × Reviewer % (IRDAI 2023 trap).
- **Forgetting that pie shows distribution of total** — i.e., 19% of 3500 = 665 is co.'s employee count.
- **Mixing up "absolute" vs "%"** — "absolute return" = ₹ value, not %.
- **Multi-stage Q chain.** When a Q references a result from a prior Q, recompute or trust your prior work — don't approximate the chain twice.

## Sources cross-referenced

- [Smartkeeda Pie + Bar Combo](https://www.smartkeeda.com/quantitative-aptitude/data-interpretation-questions/)
- [BankersAdda Combo DI](https://www.bankersadda.com/data-interpretation-questions-for-bank-exams/)
- [PracticeMock Multi-Format DI](https://www.practicemock.com/blog/data-interpretation-questions/)
- IRDAI Grade A 2023 Phase 1 (EduTap recollected, Q1-5 P/Q/R/S/T pie + reviewer bar)
- [IBPS Guide Combo DI](https://www.ibpsguide.com/data-interpretation-questions/)
