---
level: 6
title: Risk Management Cycle
subject: Insurance
exam: IRDAI
difficulty: 2
xp: 20
boss: false
completed: false
score: 0
date_completed: 
tags: [level, insurance, month1, foundation]
probability: high
module: descriptive
---

> [!level-header] Level 6 · Risk Management Cycle · ★★☆☆☆ · 20 XP
> **IRDAI** · high · ~7 min read · ~10 min answer

> [!briefing] The Briefing
> Risk management is the process of figuring out what can go wrong, how badly, and what to do about it. It's the same cycle a derivatives desk runs every morning — only the labels change.
> 
> **The four-step cycle:**
> 
> 1. **Identify** — What risks exist?
> 2. **Assess** — How likely, how big?
> 3. **Mitigate / Treat** — What do we do about them?
> 4. **Monitor** — Has anything changed? Loop back to step 1.
> 
> Trader analogy you already know: a desk identifies exposures (delta, gamma, vega, theta), measures them (VaR, stress tests, scenarios), mitigates them (hedge with options, futures, swaps), then monitors continuously (real-time risk dashboard). Insurance is just risk management for events that don't have a liquid market — fires, deaths, lawsuits.
> 
> ---
> 
> **Step 1 — Identify.** What can hurt the business? Tools: brainstorming, checklists, SWOT, audits, incident logs, supply-chain mapping. Risks fall into categories:
> - **Pure risks** (only loss possible) — fire, theft, death.
> - **Speculative risks** (gain or loss) — investments, currency, market positions.
> - **Insurance** only handles pure risks; speculative risks are managed through hedging and capital.
> 
> **Step 2 — Assess.** Two dimensions:
> - **Frequency** — how often does this risk materialise?
> - **Severity** — how big is each loss when it does?
> 
> Plot them on a 2x2 matrix and you get the classic **risk grid:**
> - High frequency, low severity → retain (small recurring losses).
> - Low frequency, high severity → transfer via insurance (catastrophes).
> - High frequency, high severity → avoid the activity altogether.
> - Low frequency, low severity → ignore.
> 
> Quantitative tools: probability distributions, expected loss = frequency × severity, **Value at Risk (VaR)**, Monte Carlo simulation.
> 
> **Step 3 — Mitigate.** Four classical responses (the "4Ts"):
> - **Tolerate / Retain** — accept the risk and self-fund losses (deductibles, captives).
> - **Treat / Reduce** — install fire alarms, safety procedures, training.
> - **Transfer** — buy insurance, outsource, hedge.
> - **Terminate / Avoid** — exit the activity entirely.
> 
> **The trap:** Insurance is only ONE form of risk transfer, not the only one. Captive insurance, derivatives, hedging, contractual indemnities, and securitisation (cat bonds) are all transfer mechanisms. Writing "transfer = insurance" loses marks.
> 
> **Step 4 — Monitor.** Risk profiles change. New regulations, new technology, new geopolitics. Monitoring closes the loop. **Enterprise Risk Management (ERM)** frameworks formalise this:
> - **COSO ERM (2017)** — integrated framework with 5 components and 20 principles.
> - **ISO 31000 (2018)** — risk management principles & guidelines.
> - **Basel III** — banking-sector capital adequacy framework, also relevant for bancassurance.
> 
> ---
> 
> **Applied to a steel manufacturer:** Identify (fire in plant, supply disruption from iron ore, currency on coking-coal imports, accident liability, environmental fines) → Assess (most severe = plant fire; most frequent = small accidents) → Mitigate (sprinklers + fire policy for catastrophe; safety training for accidents; forex forwards for imports; captive for retained risk) → Monitor (annual ERM review).
> 
> **2026 context:** With **fiscal deficit at 4.4% of GDP**, **GDP growth at 7.4%**, and **Insurance Amendment Act 2025** opening 100% FDI (assent 20 December 2025), Indian corporates are formalising ERM faster than ever — partly driven by SEBI's BRSR (Business Responsibility and Sustainability Reporting) mandate which requires top-1000 listed firms to report risk-management practices including climate, governance, and supply-chain risks.
> 
> **The bigger trap:** Don't conflate **risk management** (the broad discipline) with **insurance** (one tool within it). Examiners test this distinction.

> [!challenge] Your Challenge
> Outline the risk management cycle. Apply it to a steel manufacturer's risk inventory.
> 
> ⏱ 10 minutes · 10 marks

> [!my-answer] Your Answer ✍️
> *Write your answer here in your own words. Don't scroll to the model answer until you're done.*
> 
> *When ready, ask Claude: "grade Level 6" — Claude reads this callout, compares against the model answer and scoring checklist, then appends a `[!grader]` feedback block to this file with a 0-5 score and what to add.*

> [!tip]- Reveal Model Answer
> **1. The Risk Management Cycle.**
> Risk management is a continuous, four-step process:
> 1. **Identify** — catalogue all risks (pure and speculative).
> 2. **Assess** — measure frequency and severity, plot on a risk grid.
> 3. **Mitigate** — choose between Tolerate, Treat, Transfer, Terminate (the 4 Ts).
> 4. **Monitor** — review continuously and feed back into identification.
> 
> Frameworks: **COSO ERM (2017)**, **ISO 31000 (2018)**.
> 
> **2. Application to a steel manufacturer.**
> 
> **Identify:**
> - Plant fire / explosion (pure, high severity)
> - Iron ore supply disruption (speculative)
> - Currency exposure on coking coal imports (speculative)
> - Worker accidents (pure, frequent)
> - Environmental fines / pollution liability (pure)
> - Cyber risk on SCADA systems (pure, emerging)
> 
> **Assess:**
> - High frequency, low severity → minor worker injuries.
> - Low frequency, high severity → catastrophic plant fire.
> - Continuous, moderate impact → currency volatility.
> 
> **Mitigate:**
> - **Tolerate:** Small worker injury claims via captive / deductible.
> - **Treat:** Sprinkler systems, safety training, ISO 45001 OHS certification.
> - **Transfer:** Standard Fire and Special Perils policy (insurance), forex forwards (hedging), public liability insurance.
> - **Terminate:** Exit a particularly dangerous downstream process if NPV negative after risk loading.
> 
> **Monitor:**
> Annual ERM review under COSO. SEBI BRSR mandates climate-risk and supply-chain-risk disclosure for top-1000 listed firms.
> 
> **3. 2026 relevance.**
> With **Insurance Amendment Act 2025** opening 100% FDI (assent 20 December 2025) and **GDP growth at 7.4%**, foreign insurers and reinsurers are entering with global ERM templates. Indian manufacturers are upgrading from buying-policies-only to integrated ERM as part of board-level governance.
> 
> **Score yourself:**
> - [ ] Did I list all four steps of the cycle?
> - [ ] Did I distinguish pure from speculative risks?
> - [ ] Did I list the 4 Ts of risk treatment?
> - [ ] Did I cite COSO ERM or ISO 31000?
> - [ ] Did I apply the framework concretely to a steel manufacturer?

> [!score] Mark It Done
> Self-score (0-5): `INPUT[slider(minValue(0), maxValue(5), addLabels()):score]`
> 
> Completed: `INPUT[toggle:completed]`
> 
> Date completed: `INPUT[date:date_completed]`

> [!deep-dive]- Go Deeper
> 📋 Concept note: [[Reference/Concepts/Insurance/Risk-and-Insurance]]
> 🗺️ Mindmap: ![[_assets/mindmaps/insurance/Insurance-Mindmaps_page1.png]]
> 🎯 Verified facts: [[Reference/fact_verification_may2026]]
