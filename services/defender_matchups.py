# services/defender_matchups.py

import pandas as pd


def estimate_primary_defender(player_position, opposing_lineup):
    """
    Simple heuristic defender assignment.
    Can later be replaced with tracking data.
    """
    position_map = {
        "PG": ["PG", "SG"],
        "SG": ["SG", "SF"],
        "SF": ["SF", "SG"],
        "PF": ["PF", "SF"],
        "C": ["C", "PF"]
    }

    eligible = [
        p for p in opposing_lineup
        if p["position"] in position_map.get(player_position, [])
    ]

    if not eligible:
        return None

    # choose defender with highest minutes
    return max(eligible, key=lambda x: x.get("minutes", 0))


def build_defender_table(player_games, lineup_data):
    """
    Returns dataframe with defender context per game
    """
    rows = []

    for _, row in player_games.iterrows():
        defenders = lineup_data.get(row["game_id"], [])
        defender = estimate_primary_defender(row["position"], defenders)

        rows.append({
            "player_id": row["player_id"],
            "game_id": row["game_id"],
            "primary_defender_id": defender["player_id"] if defender else None
        })

    return pd.DataFrame(rows)
