import streamlit as st
from utils.data_loader import load_daily_data
from utils.kpi import calculate_kpis

st.set_page_config(page_title="KPIs")

st.header("📊 Key Metrics")

# Load data
daily_df = load_daily_data()

# Calculate KPIs
kpis = calculate_kpis(daily_df)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Occupancy",
    f"{kpis['current_occupancy']*100:.0f}%",
    delta=f"{kpis['occupancy_trend']*100:.1f}%"
)

col2.metric(
    "Avg Rate",
    f"{kpis['avg_rate']:,.0f} ETB"
)

col3.metric(
    "Revenue",
    f"{kpis['revenue']:,.0f} ETB"
)

col4.metric(
    "Rooms Left",
    f"{kpis['rooms_left']}"
)

st.divider()

st.subheader("📄 Recent Data")
st.dataframe(daily_df.tail(10), width='stretch')

