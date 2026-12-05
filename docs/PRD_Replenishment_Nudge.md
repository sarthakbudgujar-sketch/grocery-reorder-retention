# PRD: Smart Replenishment Nudge & 1-Tap Reorder Drawer

**Owner:** Sarthak Budgujar | **Status:** Proposed (v1.0) | **Primary KPI:** 30-Day Reorder Rate

---

## 1. Context & Problem Statement
Analysis of **33.8M+ Instacart order-product records (`3.42M` orders, `206K` customers)** shows an overall **~59% item-line reorder rate**, skewed toward core weekly staples while occasional categories and early-tenure shoppers (orders `1–3`) suffer high drop-off between trips.

Sending generic promotional pushes fatigues users and increases notification opt-outs. Instead, nudges must be **personalized to each user's SKU-level replenishment cadence**.

## 2. Proposed Solution & Wireframe Scope
1. **Cadence-Aware Replenishment Nudge (P0):** Compute user-item median `days_since_prior_order` for high-frequency staples (`>= 2` prior orders) and trigger a pre-built cart prompt `1 day` before predicted depletion.
2. **"Buy It Again" Quick-Add Carousel on Home & Cart (P0):** Surface top 8 overdue staples ranked by personal reorder probability with 1-tap `+` add.
3. **Habit-Builder Milestone (Order 1 -> Order 3) (P1):** Guided weekly-list template for new users in their first 21 days to accelerate habit formation.

## 3. RICE Prioritization
| Initiative | Reach / mo | Impact | Confidence | Effort (wks) | RICE Score |
| :--- | :---: | :---: | :---: | :---: | :---: |
| "Buy It Again" 1-Tap Carousel | 120,000 | 2.0 | 85% | 2.5 | **81,600** |
| Cadence-Aware Replenishment Push | 95,000 | 3.0 | 75% | 4.0 | **53,438** |
| New-User 3-Order Habit Checklist | 40,000 | 2.0 | 70% | 3.0 | **18,667** |

## 4. Experiment Design (A/B Test)
- **Hypothesis:** Triggering a cadence-timed 1-tap replenishment reminder `1 day` prior to a user's median staple interval increases `30-Day Repeat Order Rate` without spiking notification opt-outs.
- **Population:** Active shoppers with `>= 2` prior orders and at least 3 recurring staple SKUs.
- **Primary Metric:** `30-Day Repeat Order Rate` (`% of cohort placing >= 1 order in 30 days`).
- **Secondary Metrics:** Items per Order (Basket Size), Time Between Orders, Carousel Add-to-Cart Rate.
- **Guardrail Metrics:** Push Notification Opt-Out Rate (`<= +0.3 pp`), Unsubscribe/Mute Rate, Order Cancellation Rate (from accidental 1-tap adds).
