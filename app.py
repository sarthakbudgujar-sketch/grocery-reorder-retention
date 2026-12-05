import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Grocery Replenishment & Retention Simulator",
    page_icon="🥑",
    layout="wide",
)

# Representative department benchmarks derived from Instacart reorder analysis (~59% overall)
DEPARTMENT_BENCHMARKS = pd.DataFrame(
    [
        {"Department": "Dairy & Eggs", "Reorder Rate (%)": 67.0, "Avg Cadence (Days)": 7, "Order Share (%)": 16.7},
        {"Department": "Beverages", "Reorder Rate (%)": 65.3, "Avg Cadence (Days)": 8, "Order Share (%)": 8.3},
        {"Department": "Produce", "Reorder Rate (%)": 65.0, "Avg Cadence (Days)": 6, "Order Share (%)": 29.2},
        {"Department": "Bakery", "Reorder Rate (%)": 62.8, "Avg Cadence (Days)": 9, "Order Share (%)": 3.6},
        {"Department": "Snacks", "Reorder Rate (%)": 57.4, "Avg Cadence (Days)": 11, "Order Share (%)": 8.9},
        {"Department": "Frozen", "Reorder Rate (%)": 54.2, "Avg Cadence (Days)": 14, "Order Share (%)": 6.9},
        {"Department": "Pantry", "Reorder Rate (%)": 34.7, "Avg Cadence (Days)": 24, "Order Share (%)": 5.8},
        {"Department": "Personal Care", "Reorder Rate (%)": 32.1, "Avg Cadence (Days)": 28, "Order Share (%)": 1.4},
    ]
)


def simulate_nudge_impact(
    active_users: int,
    base_reorder_pct: float,
    nudge_reach_pct: float,
    nudge_conversion_pct: float,
    opt_out_rate_pct: float,
    basket_aov: float,
    gross_margin_pct: float,
) -> dict:
    """Model incremental reorders, net profit, and opt-out cost of replenishment nudges."""
    nudged_users = active_users * (nudge_reach_pct / 100.0)
    incremental_orders = nudged_users * (nudge_conversion_pct / 100.0)
    opt_outs = nudged_users * (opt_out_rate_pct / 100.0)

    new_reorder_pct = min(
        100.0, base_reorder_pct + (incremental_orders / active_users * 100.0) if active_users else base_reorder_pct
    )
    inc_gmv = incremental_orders * basket_aov
    inc_margin = inc_gmv * (gross_margin_pct / 100.0)

    return {
        "nudged_users": int(round(nudged_users)),
        "incremental_orders": int(round(incremental_orders)),
        "opt_outs": int(round(opt_outs)),
        "new_reorder_pct": new_reorder_pct,
        "inc_gmv": inc_gmv,
        "inc_margin": inc_margin,
    }


def main() -> None:
    st.title("🥑 Online Grocery Replenishment & Retention Simulator")
    st.markdown(
        "Product case study grounded in **33.8M+ Instacart order-product records (`3.42M` orders, `~59%` reorder rate)** — "
        "modeling cadence-aware replenishment nudges, RICE prioritization, and push-fatigue guardrails."
    )

    st.sidebar.header("Retention & Nudge Parameters")
    active_users = st.sidebar.number_input(
        "Monthly Active Shoppers", min_value=5_000, max_value=500_000, value=206_000, step=5_000
    )
    base_reorder = st.sidebar.slider("Baseline Reorder Rate (%)", 40.0, 75.0, 59.0, 0.5)
    nudge_reach = st.sidebar.slider("Eligible Shoppers Reached (%)", 10, 80, 45, 5)
    nudge_conv = st.sidebar.slider("Incremental Nudge Reorder Conversion (%)", 1.0, 15.0, 4.5, 0.5)
    opt_out = st.sidebar.slider("Push Opt-Out Guardrail Rate (%)", 0.1, 3.0, 0.4, 0.1)
    aov = st.sidebar.number_input("Basket AOV ($)", min_value=15, max_value=200, value=42, step=2)
    margin = st.sidebar.slider("Gross Margin (%)", 10, 45, 24)

    sim = simulate_nudge_impact(
        active_users, base_reorder, nudge_reach, nudge_conv, opt_out, aov, margin
    )

    tab1, tab2, tab3 = st.tabs(
        ["1. Department & Cadence Insights", "2. Replenishment Nudge ROI", "3. RICE & Experiment Guardrails"]
    )

    with tab1:
        c1, c2, c3 = st.columns(3)
        c1.metric("Overall Item Reorder Rate", "~59.0%")
        c2.metric("Highest-Cadence Category", "Produce (6 days)")
        c3.metric("Lowest-Retention Category", "Personal Care (32.1%)")

        fig = px.bar(
            DEPARTMENT_BENCHMARKS.sort_values("Reorder Rate (%)", ascending=True),
            x="Reorder Rate (%)",
            y="Department",
            orientation="h",
            color="Avg Cadence (Days)",
            text_auto=".1f",
            color_continuous_scale="Tealgrn_r",
        )
        fig.update_layout(title="Reorder Rate & Natural Replenishment Cadence by Department")
        st.plotly_chart(fig, width="stretch")

    with tab2:
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Shoppers Nudged", f"{sim['nudged_users']:,}")
        m2.metric("Incremental Reorders / Mo", f"+{sim['incremental_orders']:,}")
        m3.metric("Monthly Gross Margin Lift", f"${sim['inc_margin']:,.0f}")
        m4.metric(
            "Estimated Push Opt-Outs",
            f"{sim['opt_outs']:,}",
            delta="Guardrail <= 0.5%" if opt_out <= 0.5 else "Exceeds 0.5% guardrail",
            delta_color="normal" if opt_out <= 0.5 else "inverse",
        )
        st.info(
            f"Projected cohort reorder rate shifts from **{base_reorder:.1f}%** to **{sim['new_reorder_pct']:.1f}%** "
            f"(generating **${sim['inc_gmv']:,.0f}** in monthly GMV)."
        )

    with tab3:
        rice_df = pd.DataFrame(
            [
                {"Initiative": '"Buy It Again" 1-Tap Carousel', "Reach/mo": 120000, "Impact": 2.0, "Confidence": "85%", "Effort (wks)": 2.5, "RICE": 81600},
                {"Initiative": "Cadence-Aware Replenishment Push", "Reach/mo": 95000, "Impact": 3.0, "Confidence": "75%", "Effort (wks)": 4.0, "RICE": 53438},
                {"Initiative": "New-User 3-Order Habit Checklist", "Reach/mo": 40000, "Impact": 2.0, "Confidence": "70%", "Effort (wks)": 3.0, "RICE": 18667},
            ]
        )
        st.subheader("RICE-Prioritized Retention Roadmap")
        st.dataframe(rice_df, width="stretch", hide_index=True)
        st.markdown(
            """
**Experiment Guardrails (A/B Test):**
- **Primary KPI:** `30-Day Repeat Order Rate`
- **Guardrails:** Push Opt-Out Rate (`<= +0.3 pp`), Accidental 1-Tap Order Cancellation Rate (`<= +0.2 pp`)
"""
        )


if __name__ == "__main__":
    main()
