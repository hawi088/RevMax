import streamlit as st
from utils.data_loader import load_daily_data, load_room_types
from utils.recommendations import get_room_recommendations

st.set_page_config(page_title="Pricing Recommendations")

st.header("🏷️ Room Pricing Recommendations")

# Load data
daily_df = load_daily_data()
room_df = load_room_types()

recommendations_df = get_room_recommendations(room_df, daily_df)

st.dataframe(recommendations_df, width='stretch')