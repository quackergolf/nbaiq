
import joblib
import numpy as np
import pandas as pd
import torch

from api.services.db import get_db
from services.feature_engineer import build_features_for_player
from models_dl.infer import infer_lstm

# -----------------------------
# Load models ONCE
# -----------------------------
XGB_PTS = joblib.load("models/xgb_pts.joblib")
XGB_REB = joblib.load("models/xgb_reb.joblib")

ENSEMBLE_WEIGHTS = \{
    "xgb": 0.65,
    "lstm": 0.35
\}


# -----------------------------
# Fantasy Scoring
# -----------------------------
def calculate_fantasy(pts, reb, ast, stl, blk, tov):
    return (
        pts * 1.0 +
        reb * 1.2 +
        ast * 1.5 +
        stl * 3.0 +
        blk * 3.0 -
        tov * 1.0
    )


# -----------------------------
# Main Prediction Entry
# -----------------------------
def predict_player_game(player_id: int, opponent_team_id: int, game_id=None):

    # -----------------------------
    # 1. Build features
    # -----------------------------
    features_df = build_features_for_player(
        player_id=player_id,
        opponent_team_id=opponent_team_id
    )

    if features_df is None or features_df.empty:
        return None

    # Ensure correct order
    xgb_features = features_df[XGB_PTS.feature_names_in_]

    # -----------------------------
    # 2. XGBoost predictions
    # -----------------------------
    pts_xgb = float(XGB_PTS.predict(xgb_features)[0])
    reb_xgb = float(XGB_REB.predict(xgb_features)[0])

    # -----------------------------
    # 3. LSTM predictions
    # -----------------------------
    lstm_pred = infer_lstm(player_id)

    minutes_lstm = lstm_pred["minutes"]
    usage_factor = lstm_pred["usage"]

    # -----------------------------
    # 4. Blend predictions
    # -----------------------------
    points = (
        pts_xgb * ENSEMBLE_WEIGHTS["xgb"] +
        (pts_xgb * usage_factor) * ENSEMBLE_WEIGHTS["lstm"]
    )

    rebounds = (
        reb_xgb * ENSEMBLE_WEIGHTS["xgb"] +
        (reb_xgb * usage_factor) * ENSEMBLE_WEIGHTS["lstm"]
    )

    # -----------------------------
    # 5. Estimate secondary stats
    # -----------------------------
    assists = points * 0.30
    steals = points * 0.05
    blocks = rebounds * 0.10
    turnovers = usage_factor * 3.2

    fantasy = calculate_fantasy(
        points, rebounds, assists, steals, blocks, turnovers
    )

    return \{
        "player_id": player_id,
        "opponent_team_id": opponent_team_id,
        "minutes": round(minutes_lstm, 1),
        "points": round(points, 1),
        "rebounds": round(rebounds, 1),
        "assists": round(assists, 1),
        "steals": round(steals, 1),
        "blocks": round(blocks, 1),
        "turnovers": round(turnovers, 1),
        "fantasy_points": round(fantasy, 1)
    \}
