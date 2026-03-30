import pandas as pd
from pathlib import Path

# Base path (project root)
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def load_daily_data():
    file_path = DATA_DIR / "daily_data.csv"
    df = pd.read_csv(file_path)

    # Convert Date
    df['Date'] = pd.to_datetime(df['Date'])

    # 🔥 FIX OCCUPANCY COLUMN
    if df['Occupancy'].dtype == 'object':
        df['Occupancy'] = (
            df['Occupancy']
            .str.replace('%', '')   # remove %
            .astype(float) / 100    # convert to decimal
        )

    return df

def load_room_types():
    file_path = DATA_DIR / "room_types.csv"
    df = pd.read_csv(file_path)
    return df


def load_events():
    file_path = DATA_DIR / "upcoming_events.csv"
    df = pd.read_csv(file_path)

    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'])

    return df