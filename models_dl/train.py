# models_dl/train.py

import os
import joblib
import pandas as pd
from models_dl.dataset import PlayerSequenceDataset
from models_dl.model import build_lstm

MODEL_DIR = "models/dl_checkpoints"
SCALER_PATH = os.path.join(MODEL_DIR, "scaler.joblib")
MODEL_PATH = os.path.join(MODEL_DIR, "final_model.keras")

def train():
    os.makedirs(MODEL_DIR, exist_ok=True)

    # Example input table (replace with your feature table)
    df = pd.read_sql(
        "SELECT * FROM player_features",
        "sqlite:///data/db/nba_stats.db"
    )

    feature_cols = [
        "pts",
        "reb",
        "ast",
        "stl",
        "blk",
        "tov",
        "minutes"
    ]

    dataset = PlayerSequenceDataset(
        df=df,
        feature_cols=feature_cols,
        target_col="pts",
        sequence_length=10
    )

    X, y = dataset.build()

    model = build_lstm(
        input_shape=(X.shape[1], X.shape[2]),
        output_dim=1
    )

    model.fit(
        X,
        y,
        epochs=20,
        batch_size=32,
        validation_split=0.1,
        verbose=1
    )

    model.save(MODEL_PATH)
    joblib.dump(dataset.get_scaler(), SCALER_PATH)

    print("✅ Model and scaler saved")

if __name__ == "__main__":
    train()
