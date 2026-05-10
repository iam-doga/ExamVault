---
subject: Insurance
topic: Parametric Insurance
subtopics: [Index-Based Insurance, Trigger Mechanisms, Basis Risk, PMFBY, Climate Risk, Catastrophe Insurance]
exams: [IRDAI]
pyq_count: 1
priority: critical
last_reviewed: null
source: ai-research

irdai_probability: high
sebi_probability: na
answer_practiced: false
---
# Parametric Insurance

## Quick Summary
Parametric insurance pays a fixed amount when a pre-defined, objectively measurable event trigger is breached — regardless of the actual loss suffered. Unlike traditional indemnity insurance (which reimburses actual loss after investigation), parametric insurance eliminates the claims assessment process entirely. IRDAI 2024 Phase 2 directly asked: "Describe how parametric insurance works and its potential applications in India." This is a near-certain repeat topic given India's climate vulnerability and IRDAI's push for innovation.

## Core Concepts

### How Parametric Insurance Works

**Traditional (Indemnity) Insurance:**
Event occurs → Policyholder files claim → Surveyor assesses damage → Loss quantified → Claim paid (weeks/months)

**Parametric Insurance:**
Event occurs → Pre-defined trigger breached (e.g., rainfall > 200mm in 24 hours) → Payout automatically released (hours/days)

The trigger is verified by an **independent third-party data source** — not by the insurer or the insured. Common data sources:
- Indian Meteorological Department (IMD) for weather
- Satellite imagery (ISRO, NASA)
- Seismic stations for earthquakes
- IoT sensors for temperature, soil moisture

### Types of Parametric Triggers

| Trigger Type | Parameter | Example Use Case |
|---|---|---|
| **Weather-based** | Rainfall (mm), wind speed (km/h), temperature (°C) | Crop insurance, outdoor event cancellation |
| **Catastrophe-based** | Earthquake magnitude (Richter), flood water level | Property, infrastructure, state government cover |
| **Index-based** | Vegetation index (NDVI from satellite), soil moisture index | Livestock, drought cover for farmers |
| **Hybrid** | Combination of multiple parameters | Multi-peril crop insurance |

### Key Terminology

- **Trigger point**: The threshold value at which payout begins (e.g., rainfall exceeding 150mm)
- **Exit point**: The threshold at which maximum payout is reached (e.g., rainfall exceeding 300mm)
- **Payout structure**: Linear or stepped between trigger and exit points
- **Basis risk**: The mismatch between the parametric payout and the actual loss suffered — the fundamental limitation of parametric insurance
- **Attachment point**: Similar to deductible — the level of loss at which coverage begins

### Basis Risk — The Critical Limitation

Basis risk is what separates parametric from indemnity insurance, and examiners love testing whether you understand this nuance.

**Example**: A farmer's crops are destroyed by localized hailstorm, but the nearest weather station (30 km away) records normal rainfall. Parametric trigger is NOT breached. Farmer gets no payout despite 100% crop loss.

**Conversely**: The weather station records extreme rainfall, triggering full payout, but the farmer's elevated field suffered no damage. Farmer receives full payout for zero loss.

**Mitigation strategies**:
- Denser weather station networks (reduce geographic basis risk)
- Satellite-based measurement (continuous spatial coverage)
- Hybrid products combining parametric trigger with minimum indemnity floor
- Multi-trigger products requiring 2+ parameters to breach

### Advantages Over Traditional Insurance

| Advantage | Why It Matters for India |
|---|---|
| **Speed of payout** (hours vs months) | Farmers need immediate cash post-disaster for next sowing season |
| **Low administrative cost** | No surveyor, no claim investigation — enables micro-insurance for poor |
| **Transparency** | Trigger is public data — no disputes about loss assessment |
| **Reduced moral hazard** | Policyholder can't inflate claims since payout is independent of actual loss |
| **Scalability** | Can cover millions of small farmers without individual assessment |
| **Reduced adverse selection** | Trigger applies to geographic area, not individual risk profile |

### Disadvantages

- **Basis risk** (as above — payout may not match actual loss)
- **Limited product awareness** among rural population
- **Requires reliable data infrastructure** (weather stations, satellites)
- **Regulatory complexity** — not all jurisdictions treat parametric products as "insurance"
- **Not suitable for all risk types** — works best for weather/catastrophe, not for theft/liability

## Applications in India

### Currently Operational

1. **PMFBY (Pradhan Mantri Fasal Bima Yojana)**: India's flagship crop insurance scheme has parametric elements — the Restructured Weather Based Crop Insurance Scheme (RWBCIS) uses weather parameters as triggers for automatic payouts. Premium: 2% for Kharif, 1.5% for Rabi crops.

2. **Nagaland Parametric Cover (2024)**: First Indian state to purchase a multi-year parametric insurance policy covering landslides and heavy rainfall — a landmark in state-level disaster risk financing.

3. **New India Assurance Parametric Product (May 2025)**: State-owned NIA launched parametric insurance for climate risks covering both retail and business customers.

4. **Dairy Farmer Heat Stress Cover**: Parametric product paying out when temperature exceeds threshold, compensating for expected milk yield loss during extreme heat.

5. **Outdoor Worker Income Protection**: Pays daily wage equivalent when temperature or air quality index crosses unsafe thresholds, preventing income loss for construction/delivery workers.

### Emerging Applications

- **Urban flood cover**: Index-based payouts when rainfall in a city crosses threshold — relevant for Mumbai, Chennai, Bengaluru
- **Fisheries**: Payout when cyclone warnings or wind speeds disrupt fishing seasons
- **Supply chain disruption**: Trigger based on port closure days, container ship delays
- **Renewable energy**: Solar irradiance shortfall or wind speed deficit covers for renewable energy producers
- **Tourism**: Event cancellation covers triggered by weather parameters

### IRDAI's Regulatory Stance

IRDAI has been actively supportive:
- Parametric products are classified under **"use and file"** approach — insurers can launch products and file documentation after, rather than waiting for pre-approval
- Products are already registered on IRDAI system
- India's parametric insurance market is projected to grow at **11.3% annually through 2028**
- IRDAI's vision of "Insurance for All by 2047" explicitly includes parametric solutions for the uninsured masses

## Key Comparisons

| Feature | Traditional (Indemnity) | Parametric |
|---|---|---|
| Payout basis | Actual loss assessed | Pre-defined trigger |
| Claims process | Survey, investigation, assessment | Automatic — data verification only |
| Speed | Weeks to months | Hours to days |
| Basis risk | None (pays actual loss) | Present (payout ≠ actual loss) |
| Cost | Higher (admin, surveyor fees) | Lower |
| Moral hazard | Present | Minimal |
| Best for | High-value assets, complex losses | Weather/catastrophe, mass market, micro-insurance |
| Data requirement | Individual loss documentation | Reliable external data source |

## PYQ Patterns

- **IRDAI 2024 Phase 2 Paper III Q6**: "Describe how parametric insurance works and its potential applications in India." (7.5 marks, 150 words)
- This was the FIRST time parametric insurance was asked. Given India's climate vulnerability + IRDAI's innovation push, expect this topic to recur.
- Examiner wants: definition → how it differs from indemnity → India-specific applications → limitations (basis risk)
- A top answer would mention: PMFBY/RWBCIS, Nagaland state cover, NIA 2025 product, growth projections

## Active Recall

1. Define parametric insurance and explain how it differs from traditional indemnity insurance. What is "basis risk" and why is it the fundamental limitation?

2. A coastal state wants to protect fishermen from cyclone-related income loss. Design a parametric insurance product: what would the trigger be, what data source would you use, and how would you structure the payout?

3. PMFBY has both indemnity and parametric components. Explain the RWBCIS (weather-based) component and why pure parametric might be better for small farmers than traditional crop insurance.

4. What are the advantages of parametric insurance for achieving IRDAI's "Insurance for All by 2047" vision? Why is it particularly suited for India's uninsured rural population?

5. New India Assurance launched a parametric climate risk product in 2025. What types of risks might this cover, and what challenges would they face in designing triggers for India's diverse geography?

## Related Concepts
- [[Risk-and-Insurance]] — risk transfer mechanisms
- [[Government-Insurance-Schemes]] — PMFBY/RWBCIS
- [[General-Insurance]] — product types
- [[Insurance-Regulation-IRDAI]] — use and file approach
- [[BIMA-Trinity]] — Bima Vistaar includes parametric elements

## Exam Relevance
| Exam | Phase | Frequency | Last Asked |
|------|-------|-----------|------------|
| IRDAI Grade A | Phase 2 Paper III | 1 time | 2024 |
| SEBI Grade A | - | Not asked | - |
| NABARD Grade A | Phase 2 (agriculture context) | Possible | - |
