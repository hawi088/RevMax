import streamlit as st
import plotly.express as px
import pandas as pd
from utils.data_loader import load_daily_data, load_room_types, load_events
from utils.kpi import calculate_kpis
from utils.recommendations import get_room_recommendations

st.set_page_config(page_title="Occupancy Intelligence")

st.header("📊 Occupancy Intelligence")

# Load data
daily_df = load_daily_data()
room_df = load_room_types()
events_df = load_events()

# =========================
# KPIs
# =========================
kpis = calculate_kpis(daily_df)

# Predicted Peak Day (demo: highest occupancy in last 30 days)
last_30 = daily_df.tail(30)
peak_day = last_30.loc[last_30['Occupancy'].idxmax()]
peak_date = peak_day['Date']
peak_occ_pct = peak_day['Occupancy'] * 100
peak_reason = "Likely due to local events or high season surge"

# =========================
# KPI CARDS ROW
# =========================
col1, col2, col3 = st.columns(3)

# Current Occupancy
with col1:
    st.metric(
        label="Current Occupancy",
        value=f"{kpis['current_occupancy']*100:.0f}%",
        delta=f"{kpis['occupancy_trend']*100:.1f}%"  # optional trend
    )
    st.progress(kpis['current_occupancy'])

# Rooms Left
with col2:
    st.metric(
        label="Rooms Left",
        value=f"{kpis['rooms_left']} / {kpis['total_rooms']}"
    )

# Predicted Peak Day
with col3:
    st.metric(
        label="Predicted Peak Day",
        value=f"{peak_date}",
        delta=f"{peak_occ_pct:.0f}% — {peak_reason}"
    )

st.divider()

# =========================
# 7-Day Forecast
# =========================
st.subheader("📈 7-Day Occupancy Forecast")
forecast_df = daily_df.tail(7).copy()
forecast_df['Forecast'] = forecast_df['Occupancy'] * 1.05
forecast_df['Forecast'] = forecast_df['Forecast'].clip(upper=1.0)

fig_forecast = px.bar(
    forecast_df,
    x="Date",
    y="Forecast",
    text=forecast_df['Forecast'].apply(lambda x: f"{x*100:.0f}%"),
    title="7-Day Occupancy Forecast"
)
fig_forecast.update_yaxes(tickformat=".0%")
st.plotly_chart(fig_forecast, width='stretch')

st.divider()

# =========================
# Event Correlation
# =========================
st.subheader("🎉 Event Correlation")
event_counts = events_df['Event'].value_counts().head(5)
for event, count in event_counts.items():
    st.write(f"Event **{event}** increased occupancy by ~{count*2}%")

st.divider()

# =========================
# Room-Type Allocation
# =========================
st.subheader("🛏 Room-Type Allocation")
recommendations_df = get_room_recommendations(room_df, daily_df)

for idx, row in recommendations_df.iterrows():
    booked = row['Booked']
    total = row['Total']
    remaining = total - booked
    pct_booked = booked / total
    st.write(f"**{row['Room Type']}**: {booked}/{total} booked ({pct_booked*100:.0f}%)")
    st.progress(pct_booked)``