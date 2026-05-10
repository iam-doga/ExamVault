---
level: 128
title: Timed Mock — Case Study with Data Table
subject: Insurance
exam: IRDAI
difficulty: 5
xp: 50
boss: false
completed: false
score: 0
date_completed: 
tags: [level, insurance, month3, mastery]
probability: high
module: descriptive
---

> [!level-header] Level 128 · Timed Mock — Case Study with Data Table · ★★★★★ · 50 XP
> **IRDAI** · high · ~6 min read · ~30 min answer

> [!briefing] The Briefing
> The **2024 IRDAI Phase 2 paper introduced data-table case studies** at scale (Zomato 2024 Q). The 2026 paper will keep this pattern. **The trap:** candidates skip the table and answer generically. Examiners deliberately put a 4-row data table in front of you to test whether you actually read numbers and reason from them.
>
> **The data-table case structure:**
> - Short scenario paragraph (insurer / context)
> - 4-row table (insurers A/B/C/D with metrics)
> - 3-4 part question testing identification + interpretation + recommendation
>
> **What examiners look for:**
> 1. **Correct identification** — pick the right outlier from the data
> 2. **Reasoning** — explain WHY the metric matters
> 3. **Regulatory action** — IRDAI's tools (solvency monitoring, intervention, enforcement)
> 4. **Forward-looking remediation** — what the insurer must do
>
> **Solvency Margin (SM) refresher:**
> - Required Solvency Margin (RSM) — calculated per IRDAI formula
> - Available Solvency Margin (ASM) — actual capital available
> - **Solvency Ratio = ASM / RSM** — must be >150% per IRDAI norms
> - <150% triggers regulatory intervention; <100% = insolvency, IRDAI takes over
>
> **Claim Ratio refresher:**
> - **Net incurred claims / Net earned premium**
> - Health insurance norm: 65-90%; >100% = paying out more than earning (loss-making line)
> - **Combined Ratio = Loss Ratio + Expense Ratio** — combined >100% = underwriting loss
>
> **2026 currency for the case:**
> - **Insurance Amendment Act 2025** (assent 20 Dec 2025, awaited commencement) — IRDAI gets disgorgement powers
> - **74 insurers** in market (24 life, 33 non-life, plus reinsurers and standalone health)
> - **Penetration 3.7%**; density USD 95
> - **Health Insurance Reforms 2024-26** — no age limit, PED 3 yrs, 1-hour cashless
> - **Star Health 2024** data breach — cybersecurity case precedent
>
> **Trader analogy:** reading a data table is reading a P&L. You don't read top-line revenue and call it a day — you read margins, leverage, and trend. Same here: solvency tells you balance sheet strength; claim ratio tells you underwriting discipline; growth rate tells you market traction; complaint rate tells you operational integrity.
>
> **The trap:** picking the "obvious" worst on one metric (e.g., highest claim ratio = "riskiest"). The riskiest insurer is the one with the **worst combination** — high claims + low solvency + high complaint rate. Holistic reading wins.
>
> **The bigger trap:** writing a generic answer about IRDAI powers without referencing the specific data points. Cite the exact ratios you read in the table.

> [!challenge] Your Challenge
>
> **Scenario:**
> The Insurance Regulatory and Development Authority of India (IRDAI) is conducting its FY26 mid-year review of standalone health insurers. Four standalone health insurers (A, B, C, D) report the following metrics:
>
> | Insurer | Solvency Ratio | Claim Ratio | Premium Growth (YoY) | Complaint Rate (per 10,000) | Cyber Audit Compliance |
> |---|---|---|---|---|---|
> | A | 240% | 78% | 22% | 4.2 | Yes |
> | B | 165% | 95% | 8% | 12.5 | Partial |
> | C | 180% | 88% | 14% | 7.0 | Yes |
> | D | 130% | 110% | 38% | 18.0 | No |
>
> **Questions:**
> (a) Identify the **most at-risk insurer** and justify with reference to the data. (8 marks)
> (b) Recommend the **regulatory actions** IRDAI should take, citing relevant powers under existing laws and the Insurance Amendment Act 2025. (8 marks)
> (c) Outline a **90-day remediation plan** the insurer must implement. (8 marks)
>
> ⏱ 30 minutes · 24 marks · ~350 words

> [!my-answer] Your Answer ✍️
> *Write your answer here in your own words. Don't scroll to the model answer until you're done.*
> 
> *When ready, ask Claude: "grade Level 128" — Claude reads this callout, compares against the model answer and scoring checklist, then appends a `[!grader]` feedback block to this file with a 0-5 score and what to add.*

> [!tip]- Reveal Model Answer
>
> **(a) Most At-Risk Insurer (8 marks)**
>
> **Insurer D is the most at-risk** — and the analysis must be **holistic**, not single-metric.
>
> 1. **Solvency Ratio of 130%** — below IRDAI's 150% comfort threshold. Triggers regulatory monitoring; one bad quarter can push it below 100% (insolvency).
> 2. **Claim Ratio of 110%** — claims outflow exceeds earned premium. Underwriting is loss-making before expense load. With expense ratio typically 25-30%, combined ratio is ~135-140% — severe underwriting deficit.
> 3. **Premium Growth of 38%** — looks positive but is the **dangerous combination** — chasing top-line growth with underpriced products. Classic adverse-selection death spiral.
> 4. **Complaint Rate of 18.0 per 10,000** — 4× sector average, signalling operational/customer-service breakdown.
> 5. **No cyber audit compliance** — non-compliant with IRDAI Cyber Security Guidelines 2023; **DPDP Act 2023** liability exposure (penalty up to **Rs 250 crore**) compounds existing solvency stress.
>
> Insurer B is second-tier risk (high claim ratio, partial cyber compliance). A and C are healthy.
>
> **(b) Regulatory Actions (8 marks)**
>
> Under existing powers and the Insurance Amendment Act 2025 (assent 20 Dec 2025, commencement awaited):
>
> 1. **Solvency intervention** — IRDAI invokes Section 64VA (existing) — directs insurer D to submit financial recovery plan within 30 days.
> 2. **Premium tariff scrutiny** — investigate underpricing pattern that produced 110% claim ratio with 38% growth. Possible **disgorgement** under Amendment Act 2025 once commenced — recover any profits made by writing underpriced policies.
> 3. **Cyber audit enforcement** — issue compliance notice under IRDAI Cyber Security Guidelines 2023; mandatory third-party audit within 60 days; suspend non-compliant operations if needed.
> 4. **Conduct supervision** — inspection of complaint resolution; engagement with Insurance Ombudsman; possible suspension of new business if pattern continues.
> 5. **Capital infusion mandate** — direct promoters (now eligible up to 100% under Amendment Act 2025) to raise **Available Solvency Margin** to 150%+.
> 6. **Public disclosure** — IRDAI may publish supervisory findings to protect prospective policyholders.
>
> **(c) 90-Day Remediation Plan (8 marks)**
>
> 1. **Days 1-15: Stabilise.** Capital raise (rights/preferential issue or promoter infusion) to lift Solvency Ratio above 150%. Engage IRDAI on revised business plan.
> 2. **Days 16-45: Re-underwrite.** Repricing of all loss-making product lines. Shift away from rapid premium growth toward profitable risk classes. Tighten underwriting standards on health insurance — age, PED disclosures (PED reduced to 3 yrs IRDAI 2024-26 reforms).
> 3. **Days 46-75: Operational reform.** Constitute Cyber Risk Committee; appoint board-level CISO; complete VAPT audit; institute 1-hour cashless pre-authorisation. Customer complaint task force to address grievances.
> 4. **Days 76-90: Governance and disclosure.** Independent forensic audit. Board-level accountability — review independent director oversight. Public disclosure of remediation milestones. Pre-emptive transparency reduces disgorgement risk under Amendment Act 2025.
>
> **Conclusion.** A 130% solvency ratio + 110% claim ratio + 38% growth is the textbook signature of an insurer chasing market share at unsustainable cost. The Amendment Act 2025 provides IRDAI sharper tools (disgorgement, share-transfer threshold review). The lesson: **growth without solvency discipline is a regulator-led wind-down waiting to happen**.
>
> **Score yourself:**
> - [ ] Did I correctly identify Insurer D as most at-risk?
> - [ ] Did I cite ALL relevant data points (130%, 110%, 38%, 18.0, no cyber)?
> - [ ] Did I cover Solvency + Claim + Growth + Complaint + Cyber dimensions?
> - [ ] Did I cite Insurance Amendment Act 2025 disgorgement / DPDP Rs 250 cr?
> - [ ] Did I structure the 90-day plan in 4 phases (stabilise → re-underwrite → operations → governance)?

> [!score] Mark It Done
> Self-score (0-5): `INPUT[slider(minValue(0), maxValue(5), addLabels()):score]`
>
> Completed: `INPUT[toggle:completed]`
>
> Date completed: `INPUT[date:date_completed]`

> [!deep-dive]- Go Deeper
> 📋 Concept note: [[Reference/Concepts/Insurance/Actuarial-Concepts]]
> 📋 Concept note: [[Reference/Concepts/Insurance/Insurance-Regulation-IRDAI]]
> 📋 Concept note: [[Reference/Concepts/Insurance/Insurance-Operations]]
> 🎯 Strategy: [[Reference/Strategy/_Selection-Strategy]]
