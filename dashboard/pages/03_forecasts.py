"""
Forecasts Page: 2025-2027 projections with scenario selector
"""
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load data
DATA_DIR = Path(__file__).parent.parent.parent / 'data' / 'processed'
try:
    df = pd.read_csv(DATA_DIR / 'enriched_dataset.csv')
    forecasts = pd.read_csv(DATA_DIR / 'forecasts_2025_2027.csv')
    df['value_numeric'] = pd.to_numeric(df['value_numeric'], errors='coerce').fillna(0)
    df['observation_date'] = pd.to_datetime(df['observation_date'], errors='coerce')
except:
    st.error("⚠️ Data files not found. Please complete Tasks 1-4 first.")
    st.stop()

st.title("🔮 2025-2027 Forecasts")

# Scenario selector
st.subheader("Select Forecast Scenario")

scenario = st.radio(
    "Impact of policy interventions and infrastructure rollout",
    ['Base Case', 'Optimistic', 'Pessimistic'],
    horizontal=True,
    help="Base case = current trajectory; Optimistic = accelerated rollout; Pessimistic = registration saturation"
)

# Map scenario to column
scenario_col = {
    'Base Case': 'Base_Case',
    'Optimistic': 'Optimistic',
    'Pessimistic': 'Pessimistic'
}[scenario]

# Create forecast visualization
fig, ax = plt.subplots(figsize=(14, 8))

# Historical data
access_series = df[
    (df['indicator_code'] == 'ACC_OWNERSHIP') & 
    (df['source_type'] == 'survey')
].sort_values('observation_date')

ax.plot(
    access_series['observation_date'],
    access_series['value_numeric'],
    marker='o',
    linewidth=4,
    color='#006633',
    markersize=12,
    label='Historical (Findex)',
    zorder=5
)

# Forecast data
forecast_years = [pd.Timestamp(f'{yr}-01-01') for yr in forecasts['Year']]
ax.plot(
    forecast_years,
    forecasts[scenario_col],
    marker='s',
    linewidth=4,
    color='#2E86AB',
    markersize=12,
    label=f'{scenario} Forecast',
    zorder=4
)

# Confidence interval (shaded area between pessimistic and optimistic)
if scenario == 'Base Case':
    ax.fill_between(
        forecast_years,
        forecasts['Pessimistic'],
        forecasts['Optimistic'],
        alpha=0.3,
        color='#FCDD09',
        label='Confidence Interval (±25%)'
    )

# Target line
ax.axhline(y=60, color='black', linestyle='--', linewidth=2.5, 
           label='NFIS-II Target (60%)', alpha=0.8)

# Format axes
ax.set_xlabel('Year', fontweight='bold', fontsize=13)
ax.set_ylabel('Account Ownership Rate (%)', fontweight='bold', fontsize=13)
ax.set_title(f'Ethiopia Financial Inclusion Forecast: {scenario} Scenario\n2027 Projection: {forecasts[scenario_col].iloc[-1]:.1f}%', 
             fontweight='bold', fontsize=15, pad=20)
ax.legend(loc='lower right', fontsize=11, framealpha=0.95)
ax.grid(True, alpha=0.3, linestyle='--')
ax.set_xlim(pd.Timestamp('2013-01-01'), pd.Timestamp('2028-01-01'))
ax.set_ylim(0, 70)

st.pyplot(fig)

# Forecast table
st.subheader("Forecast Table (2025-2027)")

display_forecasts = forecasts[['Year', 'Pessimistic', 'Base_Case', 'Optimistic']].copy()
display_forecasts.columns = ['Year', 'Pessimistic', 'Base Case', 'Optimistic']
st.dataframe(
    display_forecasts.style.format({
        'Pessimistic': '{:.1f}%',
        'Base Case': '{:.1f}%',
        'Optimistic': '{:.1f}%'
    }),
    use_container_width=True
)

# Scenario interpretation
st.subheader("Scenario Drivers & Assumptions")

if scenario == 'Base Case':
    st.markdown("""
    **Base Case (56.5% by 2027)**: Current trajectory with maturing ecosystem enablers
    
    ✅ **Drivers**:
    - Interoperability fully matured (+2.5pp usage impact by 2026)
    - QR merchant network reaches 75k merchants (+1.5pp adoption by 2026)
    - Fayda digital ID accelerates rural onboarding (+2.5pp rural inclusion by 2027)
    
    ⚠️ **Constraints**:
    - Smartphone penetration ceiling caps growth at ~60% by 2027
    - Rural infrastructure rollout follows current pace (18-24 month lag behind urban)
    - No targeted gender interventions → 16pp gap persists
    
    📊 **Confidence**: Medium (±4.5pp uncertainty range based on Task 3 validation errors)
    """)
elif scenario == 'Optimistic':
    st.markdown("""
    **Optimistic (61.0% by 2027)**: Accelerated infrastructure rollout + policy success
    
    ✅ **Accelerators**:
    - Rural 4G coverage reaches 85% by 2026 (vs 68% today) → unlocks rural inclusion
    - Merchant payments exceed 30% of transaction volume (vs <15% today) → shifts P2P dominance
    - Targeted gender interventions close 4pp of 16pp gender gap → female ownership reaches 45%
    - Feature phone USSD solutions reach 15% of non-smartphone users → bypasses smartphone ceiling
    
    📈 **Growth path**: 49% (2024) → 56.2% (2025) → 59.1% (2026) → 61.0% (2027)
    
    ⚠️ **Risks**: Requires $500M+ infrastructure investment and coordinated policy action
    """)
else:  # Pessimistic
    st.markdown("""
    **Pessimistic (55.0% by 2027)**: Registration saturation without usage growth
    
    ⚠️ **Constraints**:
    - P2P dominance persists (>80% of transaction volume) → limited merchant payment adoption
    - Rural infrastructure rollout delayed by terrain/logistics → rural ownership stalls at 32%
    - Smartphone affordability constraints limit penetration to 50% → caps maximum inclusion
    - No targeted gender interventions → 16pp gap widens to 18pp
    
    📉 **Growth path**: 49% (2024) → 52.1% (2025) → 54.3% (2026) → 55.0% (2027)
    
    💡 **Intervention needed**: Without policy action to drive active usage, registrations alone cannot drive inclusion growth
    """)