# services/feature_engineer.py

import pandas as pd
import numpy as np


def rolling_features(df, window=5):
    stats = ["points", "rebounds", "assists", "steals", "blocks", "turnovers"]

    for stat in stats:
        df[f"{stat}_rolling_{window}"] = (
            df.groupby("player_id")[stat]
              .rolling(window)
              .mean()
              .reset_index(0, drop=True)
        )

    return df


def add_context_features(df):
    df["is_home"] = df["home_away"] == "HOME"
    df["back_to_back"] = df["days_rest"] == 0
    return df


def add_vegas_features(df, vegas_df):
    return df.merge(
        vegas_df,
        on=["game_id", "team"],
        how="left"
    )


def build_model_features(df):
    feature_cols = [c for c in df.columns if "rolling" in c]
    feature_cols += ["is_home", "back_to_back", "spread", "total"]

    return df[feature_cols].fillna(0)
