import streamlit as st
import plotly.express as px
from utils.data_loader import load_daily_data
from utils.alerts import get_alerts

st.set_page_config(page_title="Analytics")

st.header("📈 Performance Insights")

daily_df = load_daily_data()
events_df = load_daily_data()  # replace with load_events() if you have events

col1, col2 = st.columns(2)

# Occupancy Trend
with col1:
    st.subheader("📊 Occupancy Trend (Last 30 Days)")
    last_30 = daily_df.tail(30)
    fig = px.line(last_30, x="Date", y="Occupancy", title="Occupancy Over Time")
    fig.update_yaxes(tickformat=".0%")
    st.plotly_chart(fig, width='stretch')

# Revenue vs Rate
with col2:
    st.subheader("💰 Revenue vs Avg Rate")
    last_60 = daily_df.tail(60)
    fig2 = px.scatter(
        last_60,
        x="Avg Rate",
        y="Revenue",
        size="Occupancy",
        color="Occupancy",
        title="Revenue vs Pricing"
    )
    st.plotly_chart(fig2, width='stretch')

st.divider()

st.header("⚠️ Active Alerts")
alerts = get_alerts(daily_df, events_df)

if alerts:
    for alert in alerts:
        st.warning(alert)
else:
    st.success("No critical alerts — everything looks good!")