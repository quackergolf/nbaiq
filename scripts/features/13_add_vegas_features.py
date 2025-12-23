
import sqlite3\
import pandas as pd\
from services.odds_api import fetch_nba_odds, normalize_odds\
\
DB_PATH = "data/nba.db"\
\
\
def main():\
    conn = sqlite3.connect(DB_PATH)\
\
    games = pd.read_sql("SELECT * FROM player_game_stats", conn)\
\
    odds_json = fetch_nba_odds()\
    odds_df = normalize_odds(odds_json)\
\
    totals = odds_df[odds_df.market == "totals"].groupby(\
        ["home_team", "away_team"]\
    )["value"].mean().reset_index().rename(columns=\{"value": "game_total"\})\
\
    games = games.merge(\
        totals,\
        left_on=["matchup"],\
        right_on=["home_team"],\
        how="left"\
    )\
\
    games["implied_team_total"] = games["game_total"] / 2\
\
    games.to_sql(\
        "player_game_stats_enriched",\
        conn,\
        if_exists="replace",\
        index=False\
    )\
\
    conn.close()\
    print("Vegas features added.")\
\
\
if __name__ == "__main__":\
    main()\
}