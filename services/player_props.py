# services/player_props.py

from services.odds_api import get_player_odds
from services.prediction_engine import predict_player_game

EDGE_THRESHOLD = 1.5  # minimum points difference to consider an edge

def compute_edge(predicted_value, vegas_line):
    edge = predicted_value - vegas_line
    pct_diff = (edge / vegas_line) * 100 if vegas_line != 0 else 0

    if abs(edge) < EDGE_THRESHOLD:
        signal = "NO EDGE"
    else:
        signal = "OVER" if edge > 0 else "UNDER"

    return {
        "predicted": round(predicted_value, 1),
        "line": round(vegas_line, 1),
        "edge": round(edge, 2),
        "pct_diff": round(pct_diff, 1),
        "signal": signal
    }

def player_props(player_id: int, opponent_team_id: int, game_id: int = None, stat="points"):
    """
    Returns projected edge for a player for a given stat
    """
    # 1. Get model projection
    pred = predict_player_game(player_id, opponent_team_id, game_id)
    predicted_value = pred.get(stat)

    # 2. Get Vegas line
    vegas_data = get_player_odds(player_id, game_id)
    vegas_line = vegas_data.get(stat, predicted_value)  # fallback to model if no line

    # 3. Compute edge
    return compute_edge(predicted_value, vegas_line)
