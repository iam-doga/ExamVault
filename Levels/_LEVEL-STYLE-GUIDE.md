---
type: style-guide
purpose: Canonical reference for every level in this vault. Subagents and the user follow this exactly.
---

# Level Style Guide

Every level note in `Levels/` follows this exact structure. **No improvising.** This is the contract.

---

## Voice

The user reading these levels is **Nitish**, 23, ex-derivatives trader, MBA, ADHD, beginner on insurance/regulation, intermediate on macro/finance.

- Write like a smart friend explaining over coffee, not a textbook.
- Use **trader analogies** when natural — but never force them.
- **Bold** key terms.
- Highlight exam traps explicitly: `**The trap:** ...`
- Include current 2026 data (penetration 3.7%, Bima Sugam launched 17 Sep 2025, repo 5.25%, fiscal deficit 4.4%, etc. — see [[Reference/fact_verification_may2026]]).
- Direct: "Insurance is risk-pooling. Period."
- Vary sentence length. Avoid academic fluff.
- Never start a section with "In this section we will explore" or similar throat-clearing.
- ADHD-aware: get to the point fast, reward attention with payoff sentences, no walls of unbroken text. Use line breaks.

---

## Frontmatter (REQUIRED on every level)

```yaml
---
level: <Phase 2: 1-135 | Phase 1 CA: 1-45>
title: <short topic title>
subject: <Insurance | ESI | Management | Finance | Economics | Commerce | Costing | CompanyLaw | Agriculture | Cross | CurrentAffairs | InsuranceAwareness | BankingAwareness | StaticGK | Computer>
exam: <IRDAI | SEBI | NABARD | ALL>
difficulty: <1-5>
xp: <10/20/30/40/50, or 3x of base for boss levels>
boss: <true | false>
completed: false
score: 0
date_completed: 
tags: [level, <subject-lower>, month1|month2|month3|ca-phase1, foundation|application|mastery|static]
probability: <near-certain | high | medium | low>
module: <descriptive | ca>
---
```

**Module split (level numbering is per-module):**
- **Phase 2 descriptive:** 135 levels numbered `level: 1` through `level: 135`, with `module: descriptive`. First 10 subjects only. Files: `Levels/Level-001-...md` to `Levels/Level-135-...md`.
- **Phase 1 CA:** 45 levels numbered `level: 1` through `level: 45`, with `module: ca`. Last 5 subjects (`CurrentAffairs`, `InsuranceAwareness`, `BankingAwareness`, `StaticGK`, `Computer`). Files: `Levels/CA-Phase1/CA-001-...md` to `Levels/CA-Phase1/CA-045-...md`.
- Yes, level numbers DO collide across modules (a "Level 1" exists in each). The `module` field disambiguates everywhere — Dashboard queries filter by module before sorting.
- See **Phase 1 CA Module** section at the end of this guide for MCQ-format details.

XP ladder:
- ★☆☆☆☆ → 10 XP
- ★★☆☆☆ → 20 XP
- ★★★☆☆ → 30 XP
- ★★★★☆ → 40 XP
- ★★★★★ → 50 XP
- **Boss = 3× base** (e.g., a ★★★★★ boss = 150 XP)

---

## Body — EXACT structure (Phase 2 descriptive levels)

Every Phase 2 descriptive level body (levels 1-135) uses these seven callouts in this order. Phase 1 CA MCQ levels (CA 1-45) use a six-callout variant — see Phase 1 CA Module section at the end of this guide.

```markdown
> [!level-header] Level X · <Title> · <stars> · <XP> XP
> **<EXAM>** · <probability tier> · ~<N> min read · ~<N> min answer

> [!briefing] The Briefing
> <400-600 words. User voice. Bolded key terms. Trader analogies where natural.
> Current 2026 data points. Exam traps highlighted. Line breaks for ADHD readability.>

> [!challenge] Your Challenge
> <The exam-style question, exactly as it would appear on the paper.>
> 
> ⏱ <minutes> minutes · <marks> marks

> [!my-answer] Your Answer ✍️
> *Write your answer here in your own words. Don't scroll to the model answer until you're done.*
> 
> *When ready, ask Claude to grade — Claude reads this callout, compares against the model answer and scoring checklist, then appends a `[!grader]` feedback block.*

> [!tip]- Reveal Model Answer
> <The 10/10 answer. Numbered points or sub-headings. Real data anchors.
> If derived from a Reference/Model-Answers/ file, paraphrase or link, do not duplicate verbatim.>
> 
> **Score yourself:**
> - [ ] Did I include <key point 1>?
> - [ ] Did I include <key point 2>?
> - [ ] Did I include <key point 3>?
> - [ ] Did I cite a current 2026 data point?
> - [ ] Did I structure clearly (numbered points / sub-headings)?

> [!score] Mark It Done
> Self-score (0-5): `INPUT[slider(minValue(0), maxValue(5), addLabels()):score]`
> 
> Completed: `INPUT[toggle:completed]`
> 
> Date completed: `INPUT[date:date_completed]`

> [!deep-dive]- Go Deeper
> 📖 Coaching: <if available — `[[Reference/Coaching/...]]`>
> 📋 Concept note: `[[Reference/Concepts/<Subject>/<filename-no-ext>]]`
> 🗺️ Mindmap: `![[_assets/mindmaps/<subject>/<file>.png]]`
> 🎯 Model answer: `[[Reference/Model-Answers/<file>]]`
```

---

## Asset paths the subagent can use

### Concept notes (Reference/Concepts/<Subject>/...)

**Insurance** (18): Actuarial-Concepts, BIMA-Trinity, Cybersecurity-Risk-Insurance, General-Insurance, Government-Insurance-Schemes, Health-Insurance, Insurance-Distribution, Insurance-History-India, Insurance-Operations, Insurance-Regulation-IRDAI, Insurance-Statistics, _IRDAI-Research-Report, Life-Insurance-Products, Parametric-Insurance, Principles-of-Insurance, Reinsurance, Risk-and-Insurance, Types-of-Insurance.

**ESI** (23): BOP-and-Trade, Demographics, Economic-History-of-India, Economics-Insurance-Nexus, Fiscal-Policy, Gender-Issues, Growth-and-Development, Health-and-Education, Human-Development, Indian-Agriculture, Indian-Political-System, Industrial-and-Labour-Policy, Inflation, International-Economic-Institutions, Monetary-Policy, Multiculturalism, Poverty-Alleviation, Regional-Cooperation, Rural-Banking, Social-Justice, Social-Movements, Sustainable-Development, Urbanization.

**Finance** (20): Alternate-Sources-of-Finance, Banking-System, Bonds, Changing-Landscape-Banking, Debt-and-Money-Market, Derivatives-Futures-Forwards-Swaps, Derivatives-Options, Direct-and-Indirect-Taxes, Equity-Markets, Finance-Commission, Financial-Inclusion, Financial-Institutions, Forex-Market, FRBM-Act, Inflation, Mutual-Funds, Public-Private-Partnership, RBI-Functions, Risk-Management, Time-Value-of-Money.

**Economics** (17): Balance-of-Payments, Business-Cycle, Classical-vs-Keynesian, Consumption-Investment-and-Multiplier, Demand-and-Supply, Elasticity, Fiscal-Policy, Foreign-Exchange-Market, Inflation-and-Phillips-Curve, IS-LM-Model, Monetary-Policy, Money-Supply-and-Demand, Monopolistic-Competition-and-Oligopoly, National-Income, Non-Banking-System, Perfect-Competition-and-Monopoly, Production-and-Costs.

**Management** (10): Communication, Corporate-Governance, HRD, Leadership-Styles, Leadership-Theories, Motivation-Content-Theories, Motivation-Process-Theories, Organizational-Behavior, Planning-Organizing, Staffing-Directing-Controlling.

**Commerce-Accountancy** (23): Accounting-Principles-and-Concepts, Accounting-Standards-Introduction, AS-10-Property-Plant-Equipment, AS-11-Foreign-Currency-Transactions, AS-13-Investments, AS-2-Inventory-Valuation, AS-9-Revenue-Recognition, Balance-Sheet, Bill-of-Exchange, Bonus-Issue-and-Rights-Issue, Buyback-of-Shares, Cash-Book-and-Subsidiary-Books, Cash-Flow-Statements, ESOP, Final-Accounts-and-Income-Statement, Financial-Information-Systems, Financial-Statement-Analysis, Financial-Statements-Overview, Introduction-to-Accounting, Journal-and-Ledger, Ratio-Analysis, Share-Capital-and-Equity, Trial-Balance.

**Costing** (15): Activity-Based-Costing, Budgeting, Contract-Costing, Job-and-Batch-Costing, Joint-Products-and-By-Products, Labor-Cost, Lean-System-and-Innovation, Marginal-Costing, Material-Cost-and-Inventory-Control, Overhead-Accounting, Overview-of-Cost-Accounting, Process-Costing, Service-Costing, Standard-Costing, Unit-Output-Costing.

**Company-Law** (9): Additional-Alternate-Nominee-Directors, Audit-and-Auditors, Board-Meetings-and-Powers, Directors-Appointment-and-Qualification, Dividends, Duties-and-Interests-of-Directors, NCLT-and-NCLAT, Prospectus-and-Allotment, Share-Capital-and-Debentures.

**Agriculture** (19): Agriculture-Challenges, Agriculture-Economics, Agriculture-Extension, Agro-Meteorology, Agronomy-and-Field-Crops, Animal-Husbandry-and-Poultry, Cropping-Patterns-and-Systems, Ecology-and-Climate-Change, Farm-and-Agricultural-Engineering, Farming-Systems, Fisheries, Forestry, Important-Agronomic-Practices, Introduction-to-Agriculture, Plantation-and-Horticulture, Rural-Development, Seeds-and-Sowing, Soil-and-Water-Conservation, Water-Resources-and-Irrigation.

### Model answers (Reference/Model-Answers/...)

Paper2-Long-01 through 15 (Insurance Amendment Act, Bima Trinity, Health Reforms, Digital Transformation, Climate-Risk-Parametric, Economic-Reforms-Insurance, Financial-Inclusion, Utility-Theory, Demographics-Insurance, AI-Insurance, Systemic-Risk, Sustainable-Development, Gender-Insurance, Rural-Insurance, Deposit-Crunch-Banking).

Paper2-Short-Answers · Paper3-Ins-01 through 05 · Paper3-Mgmt-01 through 05 · IRDAI-Case-Study-Practice.

### Mindmaps (\_assets/mindmaps/<subject>/...)

Subfolders: `agriculture/`, `esi/`, `insurance/`, `mixed/`. Files are `<topic>_pageN.png`. Embed any one or two pages relevant to the level topic. Examples:
- `![[_assets/mindmaps/insurance/Insurance-Mindmaps_page3.png]]`
- `![[_assets/mindmaps/mixed/Edutap-Management-mindmaps_page5.png]]`

### Strategy & PYQ

- `[[Reference/Strategy/_Selection-Strategy]]`
- `[[Reference/Strategy/_SEBI-Selection-Strategy]]`
- `[[Reference/Strategy/IRDAI-Study-Plan]]`
- `[[Reference/PYQ/IRDAI-Predictions]]`
- `[[Reference/PYQ/_Raw-PYQ-Database]]`

### Verified facts file

`[[Reference/fact_verification_may2026]]` — pull current 2026 numbers from here for every briefing where relevant.

---

## File naming

`Level-NNN-Slug.md` — e.g., `Level-001-What-Insurance-Is.md`, `Level-045-Boss-Foundation-Mock.md`.

---

## The 135 Phase 2 descriptive levels — full curriculum

> Phase 1 CA module curriculum (45 levels, CA-001 to CA-045) is documented in the **Phase 1 CA Module** section near the end of this guide.

### Month 1 — Foundation (Levels 1-45)

**Insurance fundamentals (Weeks 1-2, Levels 1-14)**
1. What Insurance Actually Is — risk pooling concept (★1)
2. Insurable Interest — the must-have-skin-in-the-game rule (★1)
3. Utmost Good Faith — uberrimae fidei explained (★1)
4. Indemnity & Subrogation — putting you back, no profit (★2)
5. Contribution & Proximate Cause — when multiple insurers / multiple causes (★2)
6. Risk Management Cycle — identify, assess, mitigate, transfer (★2)
7. Life Insurance Products — Term, Endowment, ULIP, Whole Life (★2)
8. General Insurance Branches — Fire, Marine, Motor, Health (★2)
9. Reinsurance & GIC Re — insurance for insurers (★3)
10. Insurance Penetration & Density — India's 3.7% problem (★2)
11. History of Insurance in India — 1818 to 2026 (★2)
12. **BOSS:** Bima Trinity — Sugam, Vistaar, Vahaak (★3, boss)
13. Insurance Distribution — agents, brokers, bancassurance, online (★2)
14. IRDAI — mandate, structure, powers (★2)

**Insurance regulation & current developments (Week 3, Levels 15-21)**
15. **BOSS:** Insurance Amendment Act 2025 — full decode (★4, boss)
16. FDI in Insurance — 26→49→74→100% journey (★3)
17. Health Insurance Reforms 2024-26 — no age limit, PED 3yr, etc. (★3)
18. PMFBY — crop insurance scheme deep-dive (★3)
19. Government Insurance Schemes — PMJJBY/PMSBY/APY/Ayushman (★3)
20. Cyber Risk Insurance — emerging line (★3)
21. Climate Risk & Parametric Insurance (★3)

**ESI basics (Week 4, Levels 22-28)**
22. GDP — real vs nominal, components (★1)
23. Inflation — CPI vs WPI, core vs headline (★2)
24. Fiscal Deficit & FRBM (★2)
25. Monetary Policy — repo, CRR, SLR, how RBI steers (★3)
26. Union Budget 2026-27 — key numbers (★2)
27. Poverty Estimation — Tendulkar, Rangarajan, MPI (★2)
28. Financial Inclusion — PMJDY, JAM, UPI (★3)

**Management core (Week 5, Levels 29-35)**
29. Maslow & Motivation Theories (★2)
30. Leadership — trait, behavioural, contingency (★2)
31. Communication — channels, barriers, grapevine (★2)
32. HRD — concept, functions, T&D (★2)
33. Corporate Governance — Cadbury → SEBI LODR → Kotak Cttee (★3)
34. Conflict Management & Negotiation (★2)
35. Organizational Behavior — personality, perception, group dynamics (★2)

**Finance essentials (Week 6, Levels 36-42)**
36. RBI — mandate, functions, tools (★2)
37. Bond Markets — G-Sec, corporates, yield curve (★3)
38. Equity Markets — NSE, BSE, derivatives (★3)
39. Mutual Funds & SEBI MF Regulations 2026 (★3)
40. Banking — capital adequacy, Basel III, NPAs (★3)
41. Forex Markets & RBI Intervention (★3)
42. Financial Stability Reports & Systemic Risk (★3)

**Buffer & Foundation Boss (Levels 43-45)**
43. Review Quiz — Insurance Foundations (★3)
44. Review Quiz — Macro & Finance Foundations (★3)
45. **BOSS:** Foundation Synthesis Mock (★5, boss)

### Month 2 — Application (Levels 46-90)

**Insurance application (Levels 46-54)**
46. Bima Sugam — implementation status, Pehchaan ID, products (★3)
47. Reinsurance Strategy Post-Amendment — FRB cap reduction (★3)
48. Health Insurance Pricing & Adverse Selection (★3)
49. Insurance Distribution Models Compared — agency vs broker vs banca vs digital (★3)
50. Catastrophe Modeling — Kerala floods case (★4)
51. Microinsurance & Bima Vistaar (★3)
52. Insurance Fraud & Detection (★3)
53. AI in Insurance — underwriting, claims, fraud (★3)
54. **BOSS:** Insurance Sector 360° (★5, boss)

**Insurance regulation application (Levels 55-63)**
55. IRDAI Disgorgement Powers — what changes (★3)
56. Composite Licensing — debate & current status (★3)
57. IFSCA & GIFT City Insurance (★3)
58. Sandbox & Innovation Hub at IRDAI (★3)
59. Insurance Ombudsman & Grievance Redressal (★3)
60. Solvency Margin & Risk-Based Capital (★4)
61. ESG in Insurance Underwriting (★3)
62. Cross-Border Insurance & AML (★3)
63. **BOSS:** Reg 360° (★5, boss)

**ESI application (Levels 64-72)**
64. Demand-Pull vs Cost-Push Inflation — Indian context (★3)
65. Twin Deficits — CAD & Fiscal Deficit interplay (★3)
66. India's GDP Growth Story 2014-26 (★3)
67. Demographic Dividend & Window Closing (★3)
68. SDGs & India's Score (★3)
69. Gender & Inequality in India (★3)
70. Rural Economy & MGNREGA (★3)
71. Sustainable Development & Green Finance (★3)
72. **BOSS:** Macro Synthesis (★5, boss)

**Management application (Levels 73-81)**
73. Change Management & Resistance (★3)
74. Strategic Management — SWOT, Porter, BCG (★3)
75. Performance Management Systems (★3)
76. Talent Management & Succession Planning (★3)
77. DEI at Work (★3)
78. Crisis Management Case (★4)
79. Digital Transformation & Org Design (★3)
80. Ethics & Whistleblower Mechanisms (★3)
81. **BOSS:** Mgmt Mock Essay (★5, boss)

**Finance application (Levels 82-90)**
82. SEBI MF Regulations 2026 — reform decode (★4)
83. ESG / BRSR for Top 250 (★3)
84. RBI Repo Path & Inflation Targeting (★3)
85. NPA Cycle & Resolution — IBC, NARCL (★3)
86. Currency Crisis & RBI Tools (★3)
87. Capital Markets Integration & Cross-Listing (★3)
88. CBDC — Digital Rupee (★3)
89. Fintech Regulation Sandbox (★3)
90. **BOSS:** Finance Mock (★5, boss)

### Month 3 — Mastery (Levels 91-135)

**Insurance mastery (Levels 91-99)**
91. Mock Paper III Insurance Q1 — Principles Case (★4)
92. Mock Paper III Insurance Q2 — Reinsurance Strategy (★4)
93. Mock Paper III Insurance Q3 — Distribution Strategy (★4)
94. Mock Paper III Insurance Q4 — Cyber Risk Pricing (★4)
95. Mock Paper III Insurance Q5 — Health Reforms Impact (★4)
96. Mock Paper II Long — Insurance Amendment Act 24 marks (★5)
97. Mock Paper II Long — Bima Trinity 24 marks (★5)
98. Mock Paper II Long — Health Insurance Reforms 24 marks (★5)
99. **BOSS:** Insurance Full Mock (★5, boss)

**ESI mastery (Levels 100-108)**
100. Mock Paper II Long — Climate Risk Parametric (★5)
101. Mock Paper II Long — Economic Reforms & Insurance (★5)
102. Mock Paper II Long — Financial Inclusion (★5)
103. Mock Paper II Long — Demographics & Insurance (★5)
104. Mock Paper II Long — AI in Insurance (★5)
105. Mock Paper II Long — Systemic Risk (★5)
106. Mock Paper II Long — Sustainable Development (★5)
107. Mock Paper II Long — Gender & Insurance (★5)
108. **BOSS:** ESI Full Mock (★5, boss)

**Management mastery (Levels 109-117)**
109. Mock Paper III Mgmt Q1 — HRD Essay (★4)
110. Mock Paper III Mgmt Q2 — Corp Gov Essay (★4)
111. Mock Paper III Mgmt Q3 — Star Health Case (★4)
112. Mock Paper III Mgmt Q4 — Bima Sugam Case (★4)
113. Mock Paper III Mgmt Q5 — Leadership Crisis (★4)
114. Communication Management Long Essay (★5)
115. Conflict Resolution Real Case (★5)
116. Organizational Change Mega Case (★5)
117. **BOSS:** Mgmt Full Mock (★5, boss)

**Finance / Cross-exam mastery (Levels 118-126)**
118. SEBI Mock Phase 1 — Finance MCQ Set (★4)
119. SEBI Mock Phase 1 — Costing MCQ Set (★4)
120. SEBI Mock Phase 1 — Company Law MCQ Set (★4)
121. SEBI Mock Phase 1 — Mgmt + Insurance MCQ Set (★4)
122. NABARD Mock — Agriculture & Rural Dev (★4)
123. NABARD Mock — ESI for NABARD (★4)
124. RBI Mock — Macro for RBI Grade B (★4)
125. Cross-Exam Strategy — One Topic, 3 Exams (★4)
126. **BOSS:** SEBI Phase 1 Full Set (★5, boss)

**Synthesis & timed (Levels 127-135)**
127. Timed Mock — 30-min Long Answer (★5)
128. Timed Mock — Case Study with Data Table (★5)
129. Timed Mock — Compare 3 Reforms (★5)
130. Timed Mock — Predict the Trap (★5)
131. Timed Mock — Bloom's Taxonomy Synthesis (★5)
132. Timed Mock — Phase 2 Paper II Sim (★5)
133. Timed Mock — Phase 2 Paper III Sim (★5)
134. **BOSS:** Full IRDAI Phase 2 Sim (★5, boss)
135. **BOSS:** Final Mastery Essay — Future of Indian Insurance (★5, boss)

---

## Anchor example

The fully-realized template for tone, structure, and detail is `[[Levels/Level-001-What-Insurance-Is]]`. Subagents should mirror its callout sequence, voice, briefing length, model-answer detail, scoring checklist, and deep-dive links.

---

## Hard rules (do NOT violate)

1. Phase 2 descriptive levels (1-135): seven callouts in this order: `level-header → briefing → challenge → my-answer → tip → score → deep-dive`.
2. Phase 1 CA MCQ levels (CA 1-45): SIX callouts: `level-header → briefing → challenge → tip → score → deep-dive`. NO `[!my-answer]`.
3. Briefing length: 400-600 words for descriptive; ~250 words for MCQ.
4. Every briefing must include at least one **2026 data point** from `Reference/fact_verification_may2026.md` OR a directly cited PDF source.
5. Every challenge must mirror a real exam-paper question style.
6. Every level frontmatter must include all listed fields with correct types, including `module: descriptive | ca`.
7. File names: descriptive levels use `Level-001-...` through `Level-135-...`; CA levels use `CA-001-...` through `CA-045-...` in `Levels/CA-Phase1/`.
8. Boss levels get `boss: true` in frontmatter and `**BOSS:**` prefix in the title.
9. NO content placeholders (no "TBD", "<insert example>", lorem ipsum). Every level ships complete.

---

## Phase 1 CA Module (45 levels: CA 1-45, files CA-001 through CA-045)

### Purpose
The 45 levels in `Levels/CA-Phase1/` cover IRDAI Phase 1 Current Affairs + General Awareness MCQ practice (~1425 questions total). Built from Feb-Apr 2026 monthly compilations + IRDAI circulars + static GK + Computer Knowledge basics.

### Frontmatter additions for CA levels
```yaml
phase: 1
module: ca
month_covered: <2026-02 | 2026-03 | 2026-04 | static | mixed>
```

### Body structure (6 callouts, MCQ format)
```markdown
> [!level-header] Level <1-45> · <Title> · ★★★☆☆ · 30 XP
> **IRDAI** · <prob> · ~5 min read · ~25 min attempt

> [!briefing] The Briefing
> ~250 words: topic theme, fact density signals, 30-40-30 attempt strategy, one trap.

> [!challenge] Your Challenge
> Complete this **25-MCQ <topic> set** in **25 minutes**. +1 / -0.25.
> 
> **Q1.** ... (A) ... (B) ... (C) ... (D) ...
> ... [25 Qs, or 50 for monthly/topic boss, or 100 for final sim]

> [!tip]- Reveal Answer Key
> **Q1. <letter> – <answer>** — explanation [source: filename] for 2026 facts.
> ...
> **Score yourself:** [5 attempt/timing/accuracy checkboxes]

> [!score] Mark It Done
> Self-score (0-5): `INPUT[slider(minValue(0), maxValue(5), addLabels()):score]`
> Completed: `INPUT[toggle:completed]`
> Date completed: `INPUT[date:date_completed]`

> [!deep-dive]- Go Deeper
> 📋 Source: /tmp/ca_extracted/<file>.txt + IRDAI circulars
> 🎯 IRDAI Predictions: [[Reference/PYQ/IRDAI-Predictions]]
> 🃏 Flashcards: [[Practice/Flashcards/CA-2026]]
```

### CA Subject taxonomy
- `BankingAwareness` — RBI, banking sector, NBFC, fintech, payments
- `InsuranceAwareness` — IRDAI circulars, Bima Trinity, Health reforms, Amendment Act
- `CurrentAffairs` — schemes, budget, macro, international, awards, sports, days
- `StaticGK` — geography, polity, history, science (pre-2026 baseline)
- `Computer` — hardware, software, networking, security

### CA Level distribution (45 total)
- CA-001 to CA-005 (BankingAwareness, levels 1-5): RBI/MPC, banking sector, fintech, banking static, NBFC/MFI/Coop
- CA-006 to CA-010 (InsuranceAwareness, 141-145): Amendment Act, Bima Trinity, Health reforms, IRDAI circulars, sector statistics
- CA-011 to CA-015 (CurrentAffairs, 146-150): Budget Direct Tax, Budget Indirect, Schemes, Make in India/PLI, New schemes
- CA-016 to CA-020 (CurrentAffairs, 151-155): GDP/inflation, fiscal/CAD, FDI/forex, equity markets, INDEX data
- CA-021 to CA-024 (CurrentAffairs, 156-159): International summits, bilateral deals, appointments/sanctions, IMF/WB events
- CA-025 to CA-029 (CurrentAffairs, 160-164): Awards, Sports, Important Days, Appointments/Obituaries, Books/PIN
- CA-030 to CA-037 (StaticGK + Computer, 165-172): Banking acronyms, geography, polity, history, science, computer × 2, banking markets
- CA-038 to CA-040 (Boss Monthly, 173-175): Feb/Mar/Apr 2026 monthly review (50 MCQ each)
- CA-041 to CA-043 (Boss Topic Synthesis, 176-178): Banking-Insurance, Schemes-Macro, Intl-Awards-Static (50 MCQ each)
- CA-044 to CA-045 (Boss Final Sim, levels 44-45): Phase 1 GA full simulation Part 1 + Part 2 (100 MCQ each)

### Adding new monthly CA levels (post-June-1 self-running)
1. Drop new monthly compilation PDF at `/tmp/ca_pdfs/<source>-<month>-2026.pdf`
2. Run `pdftotext` → save to `/tmp/ca_extracted/`
3. Use `_templates/Level.md` as scaffold (replace 7 callouts → 6, drop `my-answer`)
4. Frontmatter: `level: <next>` + `module: ca` + `month_covered: 2026-<MM>`
5. 25 MCQs from the new month's facts
6. Add 5 new flashcards to `Practice/Flashcards/CA-2026.md`
7. The Dashboard auto-reflects via existing dataviewjs queries — no code change needed
