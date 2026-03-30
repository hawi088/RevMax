import pandas as pd
from datetime import timedelta

def get_alerts(df, events_df):
    alerts = []

    # Sort by date
    df = df.sort_values(by="Date")

    latest = df.iloc[-1]
    occupancy = latest["Occupancy"]

    # 🔴 1. Low occupancy alert
    if occupancy < 0.5:
        alerts.append("🔴 Occupancy below 50% — consider discounts or promotions.")

    # 🟡 2. Medium warning
    elif occupancy < 0.7:
        alerts.append("🟡 Occupancy is moderate — monitor pricing and demand.")

    # 🟢 3. High demand alert
    elif occupancy > 0.85:
        alerts.append("🟢 High occupancy — opportunity to increase prices.")

    # 📉 4. Sudden drop detection (last 3 days vs previous 3 days)
    if len(df) >= 6:
        recent_avg = df.tail(3)["Occupancy"].mean()
        prev_avg = df.tail(6).head(3)["Occupancy"].mean()

        if recent_avg < prev_avg - 0.15:
            alerts.append("🔴 Sudden drop in occupancy detected — investigate cancellations or competitor pricing.")

    # 📅 5. Event-based alert
    if not events_df.empty:
        today = df["Date"].max()

        for _, event in events_df.iterrows():
            event_date = event["Date"]
            days_left = (event_date - today).days

            if 0 < days_left <= 7:
                alerts.append(f"🟢 Upcoming event: {event['Event']} in {days_left} days — expect demand spike. Consider raising prices.")

    return alerts
    def event_impact_summary(events_df, occupancy_df):
    summary = {}
    for event in events_df['Event'].unique():
        # simple example: count days of event and avg occupancy bump
        event_days = events_df[events_df['Event']==event]['Date']
        avg_occ = occupancy_df[occupancy_df['Date'].isin(event_days)]['Occupancy'].mean()
        summary[event] = avg_occ
    return summary