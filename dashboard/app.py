"""
Ethiopia Financial Inclusion Dashboard - Main Entry Point
Selam Analytics | Financial Inclusion Consortium
Author: Haben Etsay | February 3, 2026

RUN FROM PROJECT ROOT:
  streamlit run dashboard/app.py
"""

import streamlit as st
import pandas as pd
from pathlib import Path
import warnings

warnings.filterwarnings("ignore")

# Set page configuration (MUST be first Streamlit command)
st.set_page_config(
    page_title="🇪🇹 Ethiopia Financial Inclusion Dashboard",
    page_icon="🇪🇹",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Ethiopia national color theme
st.markdown(
    """
<style>
    .main { background-color: #f8f9fa; }
    .stMetric { 
        background: linear-gradient(120deg, #f0f9f0 0%, #ffffff 100%); 
        border-radius: 12px; 
        padding: 18px; 
        box-shadow: 0 4px 12px rgba(0,102,51,0.12); 
        border-left: 4px solid #006633;
    }
    .css-1v0mbdj.e13qjjs20 { margin: 0 auto; }
    .stAlert { background-color: #e8f5e9; border-left: 4px solid #4caf50; }
    h1, h2, h3 { color: #006633; }
    .sidebar .sidebar-content { background-color: #ffffff; }
</style>
""",
    unsafe_allow_html=True,
)

# Header with Ethiopia flag and title
col1, col2 = st.columns([1, 6])
with col1:
    st.markdown("## 🇪🇹")
with col2:
    st.title("Ethiopia Financial Inclusion Dashboard")
    st.markdown("*Selam Analytics | Forecasting 2025–2027 Inclusion Trajectories*")

# Sidebar navigation (Streamlit auto-discovers pages/ directory)
st.sidebar.image(
    "https://upload.wikimedia.org/wikipedia/commons/7/71/Flag_of_Ethiopia.svg", width=60
)
st.sidebar.title("🧭 Navigation")
st.sidebar.markdown(
    """
This dashboard provides evidence-based insights into Ethiopia's financial inclusion journey. Select a section below to explore:

- **Overview**: Key metrics & paradox explanation  
- **Trends**: Historical data with event timeline  
- **Forecasts**: 2025-2027 projections with scenarios  
- **Scenarios**: Optimistic/base/pessimistic comparison  

*All visualizations are interactive. Hover over charts for details.*
"""
)

st.sidebar.markdown("---")
st.sidebar.subheader("📥 Data Export")
try:
    DATA_DIR = Path(__file__).parent.parent / "data" / "processed"
    if (DATA_DIR / "enriched_dataset.csv").exists():
        df = pd.read_csv(DATA_DIR / "enriched_dataset.csv")
        csv = df.to_csv(index=False)
        st.sidebar.download_button(
            label="⬇️ Download Full Dataset",
            data=csv,
            file_name="ethiopia_financial_inclusion_data.csv",
            mime="text/csv",
            help="Export complete enriched dataset (CSV format)",
        )
    else:
        st.sidebar.warning("Data files not found")
except Exception as e:
    st.sidebar.error(f"Export error: {str(e)[:50]}")

# Main content - Landing page
st.markdown(
    """
## 🌍 Welcome to Ethiopia's Financial Inclusion Forecasting System

This interactive dashboard synthesizes analysis from Tasks 1-4 of the forecasting system development, providing stakeholders with evidence-based insights into Ethiopia's digital financial transformation.

### 🔑 The Core Paradox Explained
Ethiopia has **65M+ mobile money registrations** (Telebirr 54M + M-Pesa 10M+) since 2021, yet Global Findex account ownership grew only **+3 percentage points** (46% → 49%) between 2021-2024. Our analysis reveals this stems from low **active usage** – only **42% of registered accounts show transaction activity** within 90 days.

### 💡 Key Insights Driving Our Forecasts
| Insight | Evidence | Forecast Impact |
|---------|----------|-----------------|
| **Two-stage adoption** | Registrations spike immediately; usage requires 12-24mo infrastructure maturation | Explains 2021-2024 slowdown; drives 2025-2027 acceleration |
| **Interoperability catalyst** | P2P > ATM milestone achieved April 2024 (10mo post-directive) | +4.5pp digital payment usage by 2026 |
| **Infrastructure ceiling** | Smartphone penetration 32.5% (2024); 4G coverage 68.2% | Caps maximum inclusion at ~60% by 2027 |
| **Persistent equity gaps** | 16pp gender gap; 36.5pp rural-urban divide | Requires targeted interventions to close |

### 📊 2025-2027 Forecast Summary (Base Case)
| Year | Account Ownership | Growth from 2024 | Distance to 60% Target |
|------|-------------------|------------------|------------------------|
| 2025 | 53.8% | +4.8pp | 6.2pp |
| 2026 | 55.9% | +6.9pp | 4.1pp |
| **2027** | **56.5%** | **+7.5pp** | **3.5pp** |

> ⚠️ **Critical constraint**: Without feature phone USSD solutions, Ethiopia cannot reach the NFIS-II 60% target due to smartphone penetration ceiling (~60% by 2027).

---

## 🚀 How to Use This Dashboard

1. **Navigate sections** using the sidebar menu (Overview, Trends, Forecasts, Scenarios)
2. **Interact with visualizations**:
   - Hover over charts to see precise values
   - Use date sliders to zoom into specific time periods
   - Toggle scenario radio buttons to compare projections
3. **Download data** using the export button in the sidebar
4. **Explore policy implications** in each section's recommendation panels

---

## 📚 Methodology Highlights

- **Data enrichment**: Added 8 high-value records addressing infrastructure gaps, demographic disaggregation, and policy events
- **Two-stage adoption model**: Validated against historical data (Telebirr launch: 3.2% prediction error)
- **Event impact quantification**: 14+ validated relationships with evidence-based lag structures
- **Uncertainty quantification**: ±25% optimistic / -30% pessimistic scenarios based on validation errors
- **Ethiopia-specific constraints**: Smartphone ceiling, rural infrastructure gaps, gender dynamics

---

👈 **Select a section from the sidebar to begin exploring Ethiopia's financial inclusion journey**
"""
)

# Footer with project information
st.markdown("---")
st.markdown(
    """
<div style='text-align: center; color: #555; font-size: 0.95em; padding: 15px; background-color: #f8f9fa; border-radius: 8px; margin-top: 20px;'>
    <strong>Ethiopia Financial Inclusion Forecasting System v1.0</strong><br>
    Selam Analytics © 2026 | Prepared for Financial Inclusion Consortium (NBE, DFI, Mobile Money Operators)<br>
    <em>Data Sources: World Bank Findex, National Bank of Ethiopia, Ethio Telecom, GSMA Mobile Economy 2025</em><br>
    <strong>Project Completion Date:</strong> February 3, 2026 | <strong>Forecast Horizon:</strong> 2025-2027
</div>
""",
    unsafe_allow_html=True,
)

# System status indicator (hidden from users but useful for debugging)
try:
    DATA_DIR = Path(__file__).parent.parent / "data" / "processed"
    status = (
        "✅"
        if (DATA_DIR / "enriched_dataset.csv").exists()
        and (DATA_DIR / "forecasts_2025_2027.csv").exists()
        else "⚠️"
    )
    st.sidebar.markdown(
        f"<div style='font-size: 0.8em; color: #888; margin-top: 30px;'>{status} System Status: Data loaded</div>",
        unsafe_allow_html=True,
    )
except:
    st.sidebar.markdown(
        "<div style='font-size: 0.8em; color: #888; margin-top: 30px;'>⚠️ System Status: Data loading issue</div>",
        unsafe_allow_html=True,
    )
