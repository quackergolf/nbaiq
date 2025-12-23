# services/odds_api.py

import os
import requests
import pandas as pd

ODDS_API_KEY = os.getenv("ODDS_API_KEY")
BASE_URL = "https://api.the-odds-api.com/v4/sports/basketball_nba/odds"


def fetch_odds(markets="spreads,totals"):
    if not ODDS_API_KEY:
        raise EnvironmentError("ODDS_API_KEY not set")

    params = {
        "apiKey": ODDS_API_KEY,
        "regions": "us",
        "markets": markets,
        "oddsFormat": "american"
    }

    response = requests.get(BASE_URL, params=params)
    response.raise_for_status()
    return response.json()


def normalize_odds(raw_odds):
    rows = []

    for game in raw_odds:
        home = game["home_team"]
        away = game["away_team"]

        for book in game["bookmakers"]:
            for market in book["markets"]:
                if market["key"] == "spreads":
                    for outcome in market["outcomes"]:
                        rows.append({
                            "game_id": game["id"],
                            "team": outcome["name"],
                            "spread": outcome["point"]
                        })

                if market["key"] == "totals":
                    total = market["outcomes"][0]["point"]
                    rows.append({
                        "game_id": game["id"],
                        "total": total
                    })

    return pd.DataFrame(rows)
