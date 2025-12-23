
import sqlite3
import pandas as pd
from nba_api.stats.endpoints import playergamelog
from nba_api.stats.static import players
from datetime import datetime

DB_PATH = "data/nba.db"
SEASON = "2024-25"


def get_all_players():
    return players.get_active_players()


def fetch_player_logs(player_id):
    logs = playergamelog.PlayerGameLog(
        player_id=player_id,
        season=SEASON
    ).get_data_frames()[0]
    return logs


def main():
    conn = sqlite3.connect(DB_PATH)
    all_players = get_all_players()

    all_logs = []

    for p in all_players:
        try:
            df = fetch_player_logs(p["id"])
            df["player_id"] = p["id"]
            df["player_name"] = p["full_name"]
            df["season"] = SEASON
            all_logs.append(df)
            print(f"Loaded \{p['full_name']\}")
        except Exception as e:
            print(f"Failed \{p['full_name']\}: \{e\}")

    final_df = pd.concat(all_logs, ignore_index=True)

    final_df.columns = final_df.columns.str.lower()

    final_df.to_sql(
        "player_game_stats",
        conn,
        if_exists="replace",
        index=False
    )

    conn.close()
    print("player_game_stats table written successfully.")


if __name__ == "__main__":
    main()
