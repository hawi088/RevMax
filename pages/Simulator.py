import streamlit as st
from utils.data_loader import load_daily_data

st.set_page_config(page_title="What-If Simulator")

st.header("🎮 What-If Simulator")
st.caption("Drag the slider to test price change scenarios")

daily_df = load_daily_data()
current_occupancy = daily_df["Occupancy"].iloc[-1]
current_revenue = daily_df["Revenue"].iloc[-1]

col1, col2, col3 = st.columns(3)

with col1:
    price_change = st.slider(
        "Price Change (%)",
        min_value=-30,
        max_value=30,
        value=0,
        step=5
    )

with col2:
    new_occupancy = current_occupancy * (1 - price_change / 200)
    st.metric(
        "Projected Occupancy",
        f"{new_occupancy*100:.0f}%",
        delta=f"{(new_occupancy - current_occupancy)*100:.1f}%"
    )

with col3:
    new_revenue = current_revenue * (1 + price_change / 100) * (new_occupancy / current_occupancy)
    st.metric(
        "Projected Revenue",
        f"{new_revenue:,.0f} ETB",
        delta=f"{new_revenue - current_revenue:,.0f} ETB"
    )