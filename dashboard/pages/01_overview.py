"""
Overview Page: Key metrics and paradox explanation
"""

import streamlit as st
import pandas as pd
from pathlib import Path

# Load data
DATA_DIR = Path(__file__).parent.parent.parent / "data" / "processed"
try:
    df = pd.read_csv(DATA_DIR / "enriched_dataset.csv")
    df["value_numeric"] = pd.to_numeric(df["value_numeric"], errors="coerce").fillna(0)
except:
    st.error("⚠️ Data files not found. Please complete Tasks 1-4 first.")
    st.stop()

st.title("📊 Overview: Key Metrics & Insights")

# Executive summary
st.markdown(
    """
### The Registration-Usage Paradox
Ethiopia experienced **65M+ mobile money registrations** between 2021-2024, yet Findex account ownership grew only **+3pp (46% → 49%)**. 
This disconnect stems from low active usage – only **42% of registered accounts show transaction activity**.
"""
)

# Key metrics cards
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="2024 Account Ownership",
        value="49.0%",
        delta="+3.0pp (2021-2024)",
        delta_color="normal",
    )

with col2:
    st.metric(
        label="Active Account Ratio",
        value="42%",
        delta="58% dormant accounts",
        delta_color="off",
    )

with col3:
    st.metric(
        label="2027 Forecast (Base)",
        value="56.5%",
        delta="+7.5pp from 2024",
        delta_color="normal",
    )

with col4:
    st.metric(
        label="P2P > ATM Milestone",
        value="✓ Achieved",
        delta="April 2024",
        delta_color="inverse",
    )

# Growth analysis
st.subheader("Growth Rate Analysis")

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### 📉 2021-2024 Slowdown")
    st.markdown(
        """
    - **Registrations**: +65M (Telebirr 54M + M-Pesa 10M+)
    - **Findex growth**: Only +3pp (46% → 49%)
    - **Root cause**: 58% of accounts dormant (no transactions in 90 days)
    - **Insight**: Registrations ≠ financial inclusion without active usage
    """
    )

with col2:
    st.markdown("#### 📈 2025-2027 Acceleration Expected")
    st.markdown(
        """
    - **Interoperability maturation**: 10-month lag complete (June 2023 → April 2024)
    - **QR merchant expansion**: 50k+ merchants onboarded (March 2024)
    - **Fayda integration**: Digital ID reducing rural onboarding friction (Sept 2024)
    - **Projection**: +7.5pp growth driven by active usage, not registrations
    """
    )

# Critical constraints
st.subheader("Critical Growth Constraints")

constraints = pd.DataFrame(
    {
        "Constraint": [
            "Smartphone Penetration",
            "4G Network Coverage",
            "Rural Agent Density",
            "Merchant Payment Adoption",
        ],
        "2024 Level": ["32.5%", "68.2%", "Low", "<15% of volume"],
        "2027 Ceiling": ["~60%", "~85%", "Medium", "~30% of volume"],
        "Impact": [
            "Caps maximum inclusion at ~60%",
            "Limits rural inclusion growth",
            "Constrains cash-in/cash-out access",
            "Slows shift from P2P dominance",
        ],
    }
)

st.dataframe(constraints, use_container_width=True)

# Policy implications
st.subheader("Policy Implications")

st.markdown(
    """
| Timeframe | Priority | Expected Impact |
|-----------|----------|-----------------|
| **2025** | Convert P2P volume to merchant payments via consumer awareness | +1.5pp digital payment usage |
| **2026** | Accelerate rural 4G rollout to unlock Fayda's inclusion potential | +2.5pp rural ownership |
| **2027** | Deploy feature phone USSD solutions for non-smartphone users | Reach final 40% population segment |

> 💡 **Critical insight**: Without feature phone solutions, Ethiopia cannot reach the NFIS-II 60% target due to smartphone penetration ceiling (~60% by 2027).
"""
)
