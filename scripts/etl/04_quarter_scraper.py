# simplified quarter scraper template (uses nba.com endpoint)
import requests, time
import pandas as pd
from pathlib import Path

NBA_HEADERS = {
    "Host": "stats.nba.com",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept": "application/json, text/plain, */*",
    "Referer": "https://www.nba.com/"
}

def fetch_quarter_stats(game_id):
    url = "https://stats.nba.com/stats/boxscoretraditionalv2"
    params = {"GameID": game_id}
    r = requests.get(url, headers=NBA_HEADERS, params=params, timeout=10)
    r.raise_for_status()
    data = r.json()
    df = pd.DataFrame(data['resultSets'][0]['rowSet'], columns=data['resultSets'][0]['headers'])
    # parse quarter-level fields if present
    # Normalize columns to min_q1..pts_q4 etc.
    return df

if __name__ == "__main__":
    Path("data/processed/quarters").mkdir(parents=True, exist_ok=True)
    example_game = "0022400001"  # replace with actual
    df = fetch_quarter_stats(example_game)
    df.to_csv(f"data/processed/quarters/{example_game}.csv", index=False)
    print("done")
