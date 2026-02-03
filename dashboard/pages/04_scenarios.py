"""
Scenarios Page: Optimistic/base/pessimistic comparison with target progress
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load data
DATA_DIR = Path(__file__).parent.parent.parent / "data" / "processed"
try:
    forecasts = pd.read_csv(DATA_DIR / "forecasts_2025_2027.csv")
except:
    st.error("⚠️ Forecast data not found. Please complete Task 4 first.")
    st.stop()

st.title("🎯 Scenario Comparison & Target Progress")

# Target progress visualization
st.subheader("Progress Toward NFIS-II 60% Target")

fig, ax = plt.subplots(figsize=(12, 7))

# Timeline
years = [2024, 2025, 2026, 2027]
base_values = [
    49.0,
    forecasts["Base_Case"].iloc[0],
    forecasts["Base_Case"].iloc[1],
    forecasts["Base_Case"].iloc[2],
]
optimistic_values = [
    49.0,
    forecasts["Optimistic"].iloc[0],
    forecasts["Optimistic"].iloc[1],
    forecasts["Optimistic"].iloc[2],
]
pessimistic_values = [
    49.0,
    forecasts["Pessimistic"].iloc[0],
    forecasts["Pessimistic"].iloc[1],
    forecasts["Pessimistic"].iloc[2],
]
target = 60

# Scenario bars
x = range(len(years))
width = 0.25

bars_pess = ax.bar(
    [i - width for i in x],
    pessimistic_values,
    width,
    label="Pessimistic",
    color="#6A4C93",
    alpha=0.8,
)
bars_base = ax.bar(x, base_values, width, label="Base Case", color="#006633", alpha=0.9)
bars_opt = ax.bar(
    [i + width for i in x],
    optimistic_values,
    width,
    label="Optimistic",
    color="#DA121A",
    alpha=0.8,
)

# Target line
ax.axhline(
    y=target,
    color="black",
    linestyle="--",
    linewidth=3,
    label="NFIS-II Target (60%)",
    alpha=0.9,
)

# Format axes
ax.set_xlabel("Year", fontweight="bold", fontsize=12)
ax.set_ylabel("Account Ownership Rate (%)", fontweight="bold", fontsize=12)
ax.set_title(
    "2025–2027 Forecast Scenarios: Will Ethiopia Reach 60% by 2027?",
    fontweight="bold",
    fontsize=14,
    pad=20,
)
ax.set_xticks(x)
ax.set_xticklabels(years)
ax.legend(loc="upper left", fontsize=11)
ax.grid(True, alpha=0.3, axis="y")
ax.set_ylim(0, 70)

# Add value labels on bars
for bars in [bars_pess, bars_base, bars_opt]:
    for bar in bars:
        height = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width() / 2.0,
            height + 1,
            f"{height:.1f}%",
            ha="center",
            va="bottom",
            fontweight="bold",
            fontsize=9,
        )

st.pyplot(fig)

# Gap analysis
st.subheader("Gap Analysis: Distance to 60% Target")

gap_data = pd.DataFrame(
    {
        "Year": years,
        "Pessimistic Gap": [target - v for v in pessimistic_values],
        "Base Case Gap": [target - v for v in base_values],
        "Optimistic Gap": [target - v for v in optimistic_values],
    }
)


# Format gaps with color coding
def format_gap(val):
    if val <= 0:
        return f"✓ {-val:.1f}pp above target"
    elif val <= 3:
        return f"⚠️ {val:.1f}pp to target"
    else:
        return f"❌ {val:.1f}pp to target"


gap_display = gap_data.copy()
gap_display["Pessimistic Gap"] = gap_display["Pessimistic Gap"].apply(format_gap)
gap_display["Base Case Gap"] = gap_display["Base Case Gap"].apply(format_gap)
gap_display["Optimistic Gap"] = gap_display["Optimistic Gap"].apply(format_gap)

st.dataframe(gap_display, use_container_width=True)

# Equity gaps analysis
st.subheader("Persistent Equity Gaps (2024 Baseline)")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 👩 Gender Gap (16pp)")
    st.markdown(
        """
    - **Female ownership**: 41.0% (2024 Findex)
    - **Male ownership**: ~57% (estimated)
    - **Trend**: Gap widened from 14pp (2021) to 16pp (2024)
    - **2027 projection**: Gap persists at 15-18pp without targeted interventions
    
    💡 **Policy recommendation**: 
    - Female agent networks in rural areas
    - Women-focused product design (savings groups, microinsurance)
    - Financial literacy programs targeting women
    """
    )

with col2:
    st.markdown("### 🌾 Rural-Urban Divide (36.5pp)")
    st.markdown(
        """
    - **Rural ownership**: 28.5% (2024 Findex)
    - **Urban ownership**: ~65% (estimated)
    - **Drivers**: 4G coverage (68% national) and smartphone penetration (32.5%)
    - **2027 projection**: Rural growth lags urban by 18-24 months
    
    💡 **Policy recommendation**:
    - Accelerate rural 4G rollout (NIDP Phase II)
    - Agent liquidity programs for rural cash-in/cash-out
    - Fayda digital ID integration to reduce KYC barriers
    """
    )

# Critical uncertainties
st.subheader("Critical Uncertainties (±4.5pp Impact on Forecasts)")

uncertainties = pd.DataFrame(
    {
        "Uncertainty": [
            "Smartphone affordability",
            "Rural 4G rollout pace",
            "Merchant payment adoption",
            "Gender-targeted interventions",
        ],
        "Optimistic Impact": [
            "+3.0pp (penetration reaches 65%)",
            "+2.5pp (coverage reaches 85%)",
            "+2.0pp (30% of volume)",
            "+1.5pp (gap closes to 12pp)",
        ],
        "Pessimistic Impact": [
            "-2.5pp (stalls at 50%)",
            "-2.0pp (stalls at 60%)",
            "-1.5pp (P2P dominance >80%)",
            "-1.0pp (gap widens to 18pp)",
        ],
    }
)

st.dataframe(uncertainties, use_container_width=True)

# Policy recommendations table
st.subheader("Policy Recommendations by Timeframe")

recommendations = pd.DataFrame(
    {
        "Timeframe": ["2025", "2026", "2027"],
        "Priority Action": [
            "Merchant onboarding campaigns + consumer awareness",
            "Rural 4G infrastructure investment",
            "Feature phone USSD solutions rollout",
        ],
        "Expected Impact": [
            "+1.5pp digital payment usage",
            "+2.5pp rural ownership",
            "+3.0pp inclusion for non-smartphone users",
        ],
        "Key Stakeholder": [
            "EthSwitch + Mobile Network Operators",
            "Ministry of Innovation & Technology",
            "NBE + Telecommunications Provider",
        ],
    }
)

st.dataframe(recommendations, use_container_width=True)
