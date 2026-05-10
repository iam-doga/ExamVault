---
topic: data_interpretation
subtype: funnel_radar_bubble
priority: low
status: not_started
last_session: 
total_attempted: 0
correct_count: 0
avg_time_seconds: 
created: 2026-05-10
---

# Funnel / Radar / Bubble DI (Niche but Tested)

> **Parent:** [[_index|Data Interpretation]] | **Time target:** ~75-100 sec/problem after set setup
> **Frequency:** ~2% of DI questions in IBPS PO + SBI PO + IRDAI 2022-2025 (rare but unique format)
> **Difficulty:** Easy → Moderate → Hard
> **Note: Limited problems publicly available — supplement from RBI Mains DI sets via Telegram pulls when MCP is restored.**

## Status checklist
- [ ] Concept read
- [ ] 5 worked example sets solved
- [ ] Easy tier (2 sets, 10 problems) — Score: __ / 10
- [ ] Moderate tier (3 sets, 15 problems) — Score: __ / 15
- [ ] Hard tier (1 set, 5 problems) — Score: __ / 5
- [ ] **Subtype mastered** (28/30 correct)

## The shortcut

**Three sub-formats:**
1. **Funnel chart** — sequential stages (e.g., visitors → leads → MQLs → SQLs → customers); each stage shows count + drop-off rate.
2. **Radar/Spider chart** — multi-axis polygon with each axis = a metric (Math, Sci, Eng for a student). Compare across entities (e.g., 2 students' radar overlap).
3. **Bubble chart** — x, y, and bubble-size variables; rare in Bank PO but appears in RBI Mains.

**Funnel routine:**
1. Read drop-off rates between stages: stage_n → stage_n+1.
2. % conversion = stage_n+1 / stage_n × 100.
3. Total drop-off across funnel = stage_1 − stage_last.

**Radar routine:**
1. Each axis is a metric, plotted from center.
2. Read each entity's value at each axis.
3. Compare entity A vs B at single axis or sum across axes.

**Bubble routine:**
1. Three variables: x-axis, y-axis, bubble size (often = revenue or population).
2. Read each.

**Why it works:** These formats look intimidating but reduce to standard arithmetic once decoded.

## Worked example sets (5)

> [!example] Set 1 (Moderate) — Funnel chart
> **Funnel: Sales pipeline stages**
> Visitors=10,000 → Leads=2,000 → MQLs=600 → SQLs=180 → Customers=45
>
> **Q1.** Conversion % visitor→customer? Solution: 45/10,000 × 100 = **0.45%**.
> **Q2.** % drop-off lead→MQL? Solution: (2000−600)/2000 × 100 = **70%**.
> **Q3.** Stage with biggest absolute drop? Solution: V→L: 8000; L→M: 1400; M→S: 420; S→C: 135. **V→L (8000)**.
> **Q4.** If next quarter has 12,000 visitors at same conversion rates, total customers? Solution: 0.45% × 12,000 = **54**.
> **Q5.** Avg drop-off % across 4 stages? Solution: (80+70+70+75)/4 = **73.75%**.

> [!example] Set 2 (Easy) — Funnel
> **Funnel: Loan application processing by bank**
> Applications=2400 → Verified=1500 → Eligible=800 → Sanctioned=600 → Disbursed=480
>
> **Q1.** Sanctioned to disbursed conversion %? Solution: 480/600 × 100 = **80%**.
> **Q2.** Total drop-off across all stages? Solution: 2400−480 = **1920**.
> **Q3.** Disbursed as % of applications? Solution: 480/2400 × 100 = **20%**.
> **Q4.** Stage with highest drop-off rate? Solution: A→V: 37.5%; V→E: 46.7%; E→S: 25%; S→D: 20%. **V→E (46.7%)**.
> **Q5.** If next month applications are 3000 at same rates, find disbursed. Solution: 20% × 3000 = **600**.

> [!example] Set 3 (Moderate) — Radar/Spider chart
> **Radar: 3 students' marks across 5 subjects (out of 100)**
> | Subj | A | B | C |
> |---|---|---|---|
> | Math | 80 | 65 | 70 |
> | Sci | 75 | 80 | 68 |
> | Eng | 70 | 70 | 78 |
> | Hindi | 60 | 75 | 70 |
> | SocSci | 65 | 70 | 80 |
>
> **Q1.** Highest scorer in Math? Solution: A (80).
> **Q2.** Total of B's scores? Solution: 65+80+70+75+70 = **360**.
> **Q3.** Subject where C is highest among 3? Solution: SocSci (80) and Eng (78) — Eng comparison: A=70, B=70, C=78 → Eng. **C is highest in Eng and SocSci**.
> **Q4.** Avg across all 3 students per subject — pick subject with lowest? Solution: Math: 71.67; Sci: 74.33; Eng: 72.67; Hindi: 68.33; Soc: 71.67. **Hindi (68.33)**.
> **Q5.** Ratio total A : total C? Solution: A=350, C=366. Ratio ≈ **175:183**.

> [!example] Set 4 (Moderate) — Radar
> **Radar: Performance of 2 brands across 5 KPIs (score 1-100)**
> | KPI | Brand X | Brand Y |
> |---|---|---|
> | Quality | 85 | 75 |
> | Price | 60 | 80 |
> | Service | 75 | 70 |
> | Innovation | 90 | 65 |
> | Distribution | 70 | 85 |
>
> **Q1.** Brand X total? Solution: 85+60+75+90+70 = **380**.
> **Q2.** Brand Y total? Solution: 75+80+70+65+85 = **375**.
> **Q3.** KPI where X − Y is largest? Solution: ΔQ=10, ΔP=−20, ΔS=5, ΔI=25, ΔD=−15. Largest positive = **Innovation (+25)**.
> **Q4.** KPI where Y outperforms X most? Solution: Price (X is 20 lower).
> **Q5.** Average X across all KPIs? Solution: 380/5 = **76**.

> [!example] Set 5 (Hard) — Bubble chart
> **Bubble: 5 cities (x = avg age, y = annual income ₹L, bubble size = population in lakh)**
> | City | x: Age | y: Income (₹L) | Size: Pop (lakh) |
> |---|---|---|---|
> | C1 | 32 | 8 | 24 |
> | C2 | 28 | 6 | 18 |
> | C3 | 35 | 12 | 30 |
> | C4 | 40 | 10 | 22 |
> | C5 | 30 | 7 | 15 |
>
> **Q1.** Total income (city pop × avg income)? Solution: 24×8 + 18×6 + 30×12 + 22×10 + 15×7 = 192+108+360+220+105 = **985 lakh × ₹L = ₹985 cr**.
> **Q2.** City with highest individual income? Solution: C3 (₹12L).
> **Q3.** Largest population? Solution: C3 (30 lakh).
> **Q4.** Avg age weighted by population? Solution: (32×24 + 28×18 + 35×30 + 40×22 + 30×15) / 109 = (768+504+1050+880+450)/109 = 3652/109 = **33.5 yrs**.
> **Q5.** City with youngest population? Solution: C2 (28).

## Practice — Easy tier (2 sets, 10 questions)

> [!practice]- Click to expand Sets 1-2
>
> ### Set 1 *(Authored, calibrated to funnel)*
> **Funnel: E-commerce funnel**
> Visitors=50,000 → Add to cart=12,000 → Checkout=4,000 → Purchase=2,500
>
> 1. Conversion % visitor→purchase?
> 2. Highest drop-off stage?
> 3. Add-to-cart conversion %?
> 4. Total drop-off?
> 5. If visitors double next month at same rates, purchases?
>
> ### Set 2 *(Authored, calibrated to radar)*
> **Radar: 3 candidates' interview scores across 5 dimensions (out of 10)**
> | Dim | A | B | C |
> |---|---|---|---|
> | Tech | 8 | 7 | 9 |
> | Comm | 7 | 9 | 8 |
> | Logic | 9 | 8 | 7 |
> | Confidence | 6 | 8 | 9 |
> | Overall fit | 8 | 7 | 9 |
>
> 6. Top scorer overall?
> 7. Dimension where C is best?
> 8. A's total?
> 9. Avg confidence across all?
> 10. % difference total A vs total C?

## Practice — Moderate tier (3 sets, 15 questions)

> [!practice]- Click to expand Sets 3-5
>
> ### Set 3 *(Authored, calibrated to funnel — sales pipeline)*
> **Funnel: B2B sales**
> Leads=8000 → Qualified=3200 → Proposal=900 → Negotiation=400 → Closed=180
>
> 11. Closed:Lead conversion %?
> 12. Drop % Qualified→Proposal?
> 13. Largest absolute drop stage?
> 14. Avg drop % across all stages?
> 15. If leads grow by 20%, projected closed at same rate?
>
> ### Set 4 *(Authored, calibrated to radar — brand comparison)*
> **Radar: 2 cars across 6 attributes (rating /10)**
> | Attr | C1 | C2 |
> |---|---|---|
> | Mileage | 8.5 | 7.2 |
> | Comfort | 9 | 8.5 |
> | Tech | 8 | 9 |
> | Safety | 9.5 | 9.5 |
> | Price | 7 | 8.5 |
> | Style | 8 | 7.5 |
>
> 16. Total C1?
> 17. Total C2?
> 18. C1's biggest advantage?
> 19. C2's biggest advantage?
> 20. Tied attribute?
>
> ### Set 5 *(Authored, calibrated to bubble — companies)*
> **Bubble: 4 cos (x=age yrs, y=margin %, size=revenue ₹ cr)**
> | Co | Age | Margin% | Rev |
> |---|---|---|---|
> | A | 12 | 18 | 240 |
> | B | 8 | 22 | 180 |
> | C | 18 | 15 | 320 |
> | D | 6 | 25 | 120 |
>
> 21. Co with highest margin?
> 22. Co with largest revenue?
> 23. Op profit (rev × margin) of Co A?
> 24. Total op profit across all?
> 25. Co with highest absolute op profit?

## Practice — Hard tier (1 set, 5 questions)

> [!practice]- Click to expand Set 6 (over-train: SBI Mains / RBI Phase 1)
>
> ### Set 6 *(Authored, calibrated to multi-stage funnel + radar)*
> **Funnel + Radar combo: HR hiring**
> Apps=4500 → Resume screen=900 → Interview=300 → Offer=100 → Joined=75
>
> Per stage, satisfaction scores (radar 1-10): Apps=N/A, Screen=7, Interview=8, Offer=9, Joined=8.5
>
> 26. App-to-joined conversion %?
> 27. Most lossy stage (drop %)?
> 28. Avg satisfaction across measured stages?
> 29. If next year apps grow 15% at same rates, joined count?
> 30. Stage with highest satisfaction?

## Answer key

> [!success]- Click to reveal
> **Set 1:** 1. 2500/50,000×100 = 5%  2. V→Cart: 76%; Cart→Checkout: 66.67%; Checkout→Purchase: 37.5% — V→Cart largest absolute (38,000)  3. 12,000/50,000×100 = 24%  4. 50,000−2500 = 47,500  5. 5%×100,000 = 5000
> **Set 2:** 6. C: 9+8+7+9+9=42; A: 8+7+9+6+8=38; B: 7+9+8+8+7=39 → C  7. Tech, Conf, Overall fit (3)  8. 38  9. (6+8+9)/3 = 7.67  10. (42−38)/38×100 = 10.53%
> **Set 3:** 11. 180/8000×100 = 2.25%  12. (3200−900)/3200×100 = 71.88%  13. L→Q: 4800 (largest)  14. (60+71.88+55.56+55)/4 = 60.61%  15. 2.25% × 9600 = 216
> **Set 4:** 16. 50  17. 50.2  18. Mileage (+1.3)  19. Tech (+1) and Price (+1.5) — Price by 1.5  20. Safety (9.5 each)
> **Set 5:** 21. D (25%)  22. C (320)  23. 240×0.18 = 43.2  24. 240×0.18 + 180×0.22 + 320×0.15 + 120×0.25 = 43.2+39.6+48+30 = 160.8  25. C (48)
> **Set 6:** 26. 75/4500×100 = 1.67%  27. Apps→Screen: (4500−900)/4500=80% (largest)  28. (7+8+9+8.5)/4 = 8.125  29. 1.67% × 5175 = 86.42 ≈ 86  30. Offer (9)

## Common traps (5)

- **Funnel: confusing % drop with absolute drop.** A 50% drop on 1000 = 500 absolute; on 100 = 50 absolute.
- **Radar: misreading axis values.** Each axis goes from center; 8 isn't always at the same radius across axes if scaling differs.
- **Radar: not summing all axes for "best overall".** Sometimes Q wants single axis comparison, not totals.
- **Bubble: forgetting bubble size as a 3rd dimension.** Big bubble doesn't always mean best — depends on what size represents.
- **Funnel approximation overreach.** When stages are small (like 75 → 60), don't approximate — small absolute changes flip percentages.

## Sources cross-referenced

- [Smartkeeda Funnel/Radar DI](https://www.smartkeeda.com/quantitative-aptitude/data-interpretation-questions/)
- [BankersAdda New Pattern DI](https://www.bankersadda.com/data-interpretation-questions-for-bank-exams/)
- [Cracku RBI Grade B Funnel DI](https://cracku.in/rbi-grade-b-previous-papers)
- [PracticeMock New-Type DI](https://www.practicemock.com/blog/data-interpretation-questions/)
- *(Limited public sets — supplement from RBI Mains via Telegram pulls)*
