# Online Grocery Replenishment-Nudge PRD & Retention Simulator

A Product Management case study and interactive retention simulator grounded in the **Instacart Online Grocery dataset (33.8M+ order-product records across 3.42M orders, 206K users, and 49.7K products)**. Combines SQL cadence & department segmentation queries, a **1-page PRD**, **RICE-prioritized retention initiatives**, and an interactive **Streamlit Replenishment-Nudge ROI & A/B Experiment Simulator**.

---

## Problem Statement
Across `33.8M+` Instacart line items, overall reorder rate averages **`~59%`**, but repeat-purchase behavior varies sharply across product cadence and order depth:
- **High-Frequency Staples (Produce, Dairy & Eggs, Beverages):** `65%+` reorder rates with predictable `5–8 day` replenishment cycles.
- **Low-Retention / Discovery Categories (Personal Care, Pantry):** Drop below `35%` reorder rate when users aren't reminded at the natural depletion window.
- **Early-Order Churn Risk:** Users in orders `1–3` have much higher drop-off before forming a weekly grocery habit.

## Product Artifacts Included
| Artifact | Path | Purpose |
| :--- | :--- | :--- |
| **1-Page PRD & Experiment Spec** | [`docs/PRD_Replenishment_Nudge.md`](docs/PRD_Replenishment_Nudge.md) | User hypothesis, cadence triggers, RICE scoring, and notification guardrails |
| **SQL Cadence & Cohort Queries** | [`sql/instacart_reorder_cohorts.sql`](sql/instacart_reorder_cohorts.sql) | Department reorder segmentation, `days_since_prior_order` cadence, and order-depth retention |
| **Replenishment ROI Simulator** | [`app.py`](app.py) | Interactive Streamlit tool to size incremental reorders, net revenue, and notification opt-out risk |

## Run Locally
```bash
git clone https://github.com/sarthakbudgujar-sketch/grocery-reorder-retention.git
cd grocery-reorder-retention
pip install -r requirements.txt
streamlit run app.py
```
