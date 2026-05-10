---
subject: Costing
topic: Material Cost and Inventory Control
subtopics: [Direct vs Indirect Material, ABC Analysis, Stock Levels, EOQ, JIT, FIFO, LIFO, Weighted Average, Perpetual Inventory, Inventory Turnover Ratio]
exams: [SEBI, RBI]
pyq_count: 4
priority: high
last_reviewed: null
source: merged

irdai_probability: low
sebi_probability: medium
answer_practiced: false
---
# Material Cost and Inventory Control

## Quick Summary
Material cost is the largest element of cost in most manufacturing companies. Inventory control ensures sufficient stock without overstocking. Key techniques include ABC Analysis, Stock Level determination (reorder, minimum, maximum), Economic Order Quantity (EOQ), and JIT. Material pricing methods (FIFO, Weighted Average) determine the cost assigned to materials issued.

## Core Concepts

### Direct vs Indirect Material
- **Direct Material**: Directly attributable to end product (e.g., cloth for shirt)
- **Indirect Material**: Not directly attributable (e.g., machine oil, grease)

### Inventory Control Techniques

#### ABC Analysis (Always Better Control)
| Category | % of Items | % of Value | Control Level |
|----------|-----------|-----------|--------------|
| **A** | ~10-20% | ~70-80% | Tight control, frequent review |
| **B** | ~20-30% | ~15-20% | Moderate control |
| **C** | ~50-70% | ~5-10% | Loose control |

#### Stock Levels

| Level | Formula | Purpose |
|-------|---------|---------|
| **Reorder Level** | Maximum Usage x Maximum Lead Time | When to place new order |
| **Minimum Level** | Reorder Level - (Normal Usage x Normal Lead Time) | Safety stock |
| **Maximum Level** | Reorder Level + ROQ - (Min Usage x Min Lead Time) | Upper limit |
| **Average Level** | (Minimum Level + Maximum Level) / 2 | Average stock held |
| **Danger Level** | Average Usage x Emergency Lead Time | Below minimum, urgent ordering |

#### Economic Order Quantity (EOQ)
**EOQ = sqrt(2 x Annual Demand x Ordering Cost per order / Carrying Cost per unit per year)**

Also known as Wilson's Formula.
- **Ordering Cost**: Cost of placing an order (paperwork, inspection)
- **Carrying Cost**: Cost of holding inventory (storage, insurance, opportunity cost)
- EOQ minimizes **total inventory cost** (ordering + carrying)

#### JIT (Just-in-Time)
- Materials arrive **exactly when needed** for production
- Zero or minimal inventory
- Reduces carrying costs but requires reliable suppliers
- Originated in **Toyota Production System**

### Material Pricing Methods

| Method | How It Works | Impact in Inflation |
|--------|-------------|-------------------|
| **FIFO** | First purchased, first issued | Lower COGS, higher profit |
| **LIFO** | Last purchased, first issued | Higher COGS, lower profit (NOT permitted under AS-2) |
| **Weighted Average** | Average cost of all units | Moderate COGS and profit |
| **Simple Average** | Simple average of purchase prices | Does not consider quantities |

### Perpetual Inventory System
- Continuous record of inventory receipts and issues
- Updated after every transaction
- Verified through **continuous stocktaking** (physical count of items in rotation)
- Contrasts with **periodic inventory** (counted only at period-end)

### Inventory Turnover Ratio
**ITR = Cost of Goods Sold / Average Inventory**
**Average Holding Period = 365 / ITR**

Higher ratio = faster selling; Lower ratio = slow-moving stock

## PYQ Patterns
- **Total PYQs**: 4 questions
- **Exams asked**: SEBI Grade A Phase 2 (2020)
- **Key questions**: "Which is a technique of inventory management?" (ABC Analysis), stock level calculations, EOQ
- **Numerical and conceptual mix**

## Active Recall
1. What does ABC Analysis classify inventory by? Which category needs the tightest control?
2. Write the formula for Economic Order Quantity.
3. What is the difference between Reorder Level and Minimum Level?
4. Why is LIFO not permitted under AS-2?
5. What is a Perpetual Inventory System and how does it differ from periodic?

## Related Concepts
- [[Overview-of-Cost-Accounting]]
- [[AS-2-Inventory-Valuation]]
- [[Process-Costing]]
- [[Labor-Cost]]

## Exam Relevance
| Exam | Phase | Frequency | Last Asked |
|------|-------|-----------|------------|
| SEBI Grade A | Phase 2 | Medium (4 questions) | 2020 |
| RBI Grade B | Phase 2 | Possible | - |
