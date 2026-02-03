"""
Trends Page: Interactive timeline with event overlays
"""
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

# Load data
DATA_DIR = Path(__file__).parent.parent.parent / 'data' / 'processed'
try:
    df = pd.read_csv(DATA_DIR / 'enriched_dataset.csv')
    df['value_numeric'] = pd.to_numeric(df['value_numeric'], errors='coerce').fillna(0)
    df['observation_date'] = pd.to_datetime(df['observation_date'], errors='coerce')
except:
    st.error("⚠️ Data files not found. Please complete Tasks 1-4 first.")
    st.stop()

st.title("📈 Trends & Events Timeline")

# Date range selector
st.subheader("Select Date Range")
access_series = df[
    (df['indicator_code'] == 'ACC_OWNERSHIP') & 
    (df['source_type'] == 'survey')
].sort_values('observation_date')

min_date = access_series['observation_date'].min()
max_date = pd.Timestamp('2027-12-31')

date_range = st.slider(
    "View historical data and forecasts",
    min_value=min_date.to_pydatetime(),
    max_value=max_date.to_pydatetime(),
    value=(min_date.to_pydatetime(), max_date.to_pydatetime()),
    format="YYYY-MM"
)

# Filter data
start_date, end_date = date_range
filtered_access = access_series[
    (access_series['observation_date'] >= pd.Timestamp(start_date)) &
    (access_series['observation_date'] <= pd.Timestamp(end_date))
]

# Plot trends with events
fig, ax = plt.subplots(figsize=(14, 7))

# Historical data
ax.plot(
    filtered_access['observation_date'],
    filtered_access['value_numeric'],
    marker='o',
    linewidth=3,
    color='#006633',  # Ethiopia green
    markersize=10,
    label='Account Ownership (Findex)'
)

# Events overlay
events = df[df['record_type'] == 'event'].sort_values('observation_date')
event_colors = {
    'product_launch': '#FCDD09',  # Ethiopia yellow
    'policy': '#DA121A',          # Ethiopia red
    'infrastructure': '#078930',  # Dark green
    'market_entry': '#6A4C93',
    'milestone': '#4ECDC4'
}

for _, event in events.iterrows():
    if pd.notna(event['observation_date']) and start_date <= event['observation_date'].to_pydatetime() <= end_date:
        color = event_colors.get(event['category'], '#95A5A6')
        ax.axvline(
            x=event['observation_date'],
            color=color,
            linestyle='--',
            alpha=0.7,
            linewidth=1.5
        )
        ax.annotate(
            event['source_name'][:25],
            xy=(event['observation_date'], ax.get_ylim()[1]*0.85),
            xytext=(5, 0),
            textcoords='offset points',
            fontsize=8,
            rotation=30,
            color=color,
            fontweight='bold'
        )

# Format axes
ax.set_xlabel('Year', fontweight='bold', fontsize=12)
ax.set_ylabel('Account Ownership (%)', fontweight='bold', fontsize=12)
ax.set_title('Account Ownership Trend with Key Events Overlay', 
             fontweight='bold', fontsize=14, pad=15)
ax.legend(loc='lower right', fontsize=10)
ax.grid(True, alpha=0.3)
ax.set_ylim(0, 70)

st.pyplot(fig)

# Event catalog table
st.subheader("Key Events Catalog")

events_display = events[['observation_date', 'category', 'source_name']].copy()
events_display['observation_date'] = events_display['observation_date'].dt.strftime('%Y-%m')
events_display.columns = ['Date', 'Event Type', 'Description']
st.dataframe(events_display.sort_values('Date').reset_index(drop=True), use_container_width=True)

# Event impact analysis
st.subheader("Event Impact Analysis")

st.markdown("""
| Event | Date | Type | Observed Impact | Lag to Impact |
|-------|------|------|-----------------|---------------|
| Telebirr Launch | May 2021 | Product Launch | +54M registrations | 0-3 months (registration) |
| Interoperability Directive | Jun 2023 | Policy | P2P > ATM milestone | 10 months (usage) |
| QR Merchant Expansion | Mar 2024 | Infrastructure | 50k+ merchants onboarded | 6 months (adoption) |
| Fayda Integration | Sep 2024 | Product Launch | Reduced KYC friction | 14 months (rural inclusion) |

> 💡 **Key insight**: Events drive *registrations immediately* but *active usage with 12-24 month lags*. This two-stage dynamic explains the 2021-2024 paradox.
""")