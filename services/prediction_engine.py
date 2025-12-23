# services/prediction_engine.py

import joblib
import numpy as np
from models_dl.infer import predict_sequence


class PredictionEngine:
    def __init__(self):
        self.xgb_pts = joblib.load("models/xgb_pts.joblib")
        self.xgb_reb = joblib.load("models/xgb_reb.joblib")
        self.scaler = joblib.load("models/scaler.joblib")

    def predict_traditional(self, features):
        pts = self.xgb_pts.predict(features)[0]
        reb = self.xgb_reb.predict(features)[0]

        return {
            "points": round(float(pts), 1),
            "rebounds": round(float(reb), 1)
        }

    def predict_lstm(self, sequence):
        scaled = self.scaler.transform(sequence.reshape(-1, sequence.shape[-1]))
        scaled = scaled.reshape(sequence.shape)
        return predict_sequence(scaled)

    def predict_fantasy(self, stats):
        return (
            stats["points"] * 1.0 +
            stats["rebounds"] * 1.2 +
            stats.get("assists", 0) * 1.5 +
            stats.get("steals", 0) * 3 +
            stats.get("blocks", 0) * 3 -
            stats.get("turnovers", 0)
        )
