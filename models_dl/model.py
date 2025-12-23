# models_dl/dataset.py

import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

class PlayerSequenceDataset:
    def __init__(
        self,
        df: pd.DataFrame,
        feature_cols: list,
        target_col: str,
        sequence_length: int = 10
    ):
        self.df = df.sort_values(["player_id", "game_date"])
        self.feature_cols = feature_cols
        self.target_col = target_col
        self.sequence_length = sequence_length
        self.scaler = StandardScaler()

    def build(self):
        X, y = [], []

        grouped = self.df.groupby("player_id")

        for _, g in grouped:
            features = g[self.feature_cols].values
            targets = g[self.target_col].values

            if len(g) <= self.sequence_length:
                continue

            features = self.scaler.fit_transform(features)

            for i in range(len(g) - self.sequence_length):
                X.append(features[i:i + self.sequence_length])
                y.append(targets[i + self.sequence_length])

        return np.array(X), np.array(y)

    def get_scaler(self):
        return self.scaler
