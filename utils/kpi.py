import pandas as pd

def calculate_kpis(df):
    total_rooms = df["Total Rooms"].iloc[-1]  # or use df['Total Rooms'].max() if it's constant
    current_occupancy = df["Occupancy"].iloc[-1]
    rooms_sold = df["Rooms Sold"].iloc[-1]
    rooms_left = total_rooms - rooms_sold
    avg_rate = df["Avg Rate"].iloc[-1]
    revenue = df["Revenue"].iloc[-1]
    occupancy_trend = current_occupancy - df["Occupancy"].iloc[-2]

    return {
        "current_occupancy": current_occupancy,
        "rooms_left": rooms_left,
        "total_rooms": total_rooms,  # <-- add this
        "avg_rate": avg_rate,
        "revenue": revenue,
        "occupancy_trend": occupancy_trend
    }
def calculate_peak_day(df, lookback=30):
    last_days = df.tail(lookback)
    peak_day = last_days.loc[last_days['Occupancy'].idxmax()]
    return peak_day