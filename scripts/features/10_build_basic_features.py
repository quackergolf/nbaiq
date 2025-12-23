# build rolling averages, rest days, home/away etc.
import sqlite3
import pandas as pd
import numpy as np

DB = "data/db/nba_stats.db"
OUT = "data/processed/features.csv"

def build_features():
    conn = sqlite3.connect(DB)
    df = pd.read_sql("SELECT * FROM player_game_stats", conn, parse_dates=['game_date'])
    df = df.sort_values(['player_id','game_date'])
    df['rest_days'] = df.groupby('player_id')['game_date'].diff().dt.days.fillna(3).astype(int)
    for w in [3,5,10]:
        df[f'pts_{w}g'] = df.groupby('player_id')['points'].rolling(w, min_periods=1).mean().reset_index(0,drop=True)
        df[f'reb_{w}g'] = df.groupby('player_id')['rebounds'].rolling(w, min_periods=1).mean().reset_index(0,drop=True)
        # add others...
    df.to_csv(OUT, index=False)
    conn.close()
    print("basic features saved")

if __name__ == "__main__":
    build_features()
