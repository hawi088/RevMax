import streamlit as st

st.set_page_config(page_title="RevMax Dashboard", layout="wide")

# Sidebar navigation
page = st.sidebar.selectbox(
    "Navigate to:",
    ["Home", "KPIs", "Pricing Recommendations", "Simulator", "Analytics & AI"]
)

if page == "Home":
    from pages import Home
    Home.app()
elif page == "KPIs":
    from pages import KPIs
    KPIs.app()
elif page == "Pricing Recommendations":
    from pages import Pricing
    Pricing.app()
elif page == "Simulator":
    from pages import Simulator
    Simulator.app()
elif page == "Analytics & AI":
    from pages import Analytics
    Analytics.app()