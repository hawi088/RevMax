import streamlit as st
from utils.data_loader import load_daily_data
from utils.kpi import calculate_kpis

def app():
    st.title("🏨 Welcome to RevMax Dashboard")
    st.caption("Your AI-powered hotel revenue intelligence tool")

    daily_df = load_daily_data()
    kpis = calculate_kpis(daily_df)

    st.subheader("📊 Quick KPI Snapshot")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Occupancy", f"{kpis['current_occupancy']*100:.0f}%", delta=f"{kpis['occupancy_trend']*100:.1f}%")
    col2.metric("Avg Rate", f"{kpis['avg_rate']:,.0f} ETB")
    col3.metric("Revenue", f"{kpis['revenue']:,.0f} ETB")
    col4.metric("Rooms Left", f"{kpis['rooms_left']}")

    st.divider()
    st.subheader("📄 Recent Data Preview (Last 10 Days)")
    st.dataframe(daily_df.tail(10), width='stretch')

    st.divider()