import pandas as pd

def get_room_recommendations(room_df, daily_df):
    # Get latest occupancy
    latest = daily_df.sort_values(by="Date").iloc[-1]
    occupancy = latest["Occupancy"]

    recommendations = []

    for _, row in room_df.iterrows():
        room_type = row["Room Type"]
        current_rate = row["Base Price"]

        # --- RULES ---
        if occupancy > 0.8:
            new_rate = current_rate * 1.12
            reason = "High demand → increase price"
        elif occupancy < 0.5:
            new_rate = current_rate * 0.90
            reason = "Low demand → discount to attract bookings"
        else:
            new_rate = current_rate * 1.05
            reason = "Moderate demand → slight increase"

        # Special rule for Suites
        if room_type.lower() == "suite" and occupancy < 0.7:
            new_rate = current_rate * 0.93
            reason = "Suites underperforming → discount to fill"

        change_percent = ((new_rate - current_rate) / current_rate) * 100

        recommendations.append({
            "Room Type": room_type,
            "Current Rate": round(current_rate),
            "Recommended Rate": round(new_rate),
            "Change (%)": f"{change_percent:.1f}%",
            "Reason": reason
        })

    return pd.DataFrame(recommendations)