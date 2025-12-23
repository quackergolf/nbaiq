import pandas as pd
import joblib
from xgboost import XGBRegressor
from sklearn.model_selection import train_test_split

DF = "data/processed/features_with_vegas.csv"
TARGET = "points"
MODEL_OUT = "models/xgb_pts.joblib"

def train():
    df = pd.read_csv(DF, parse_dates=['game_date'])
    # minimal example: use last row per player to predict next game; preferably create train rows properly
    X = df.drop(columns=['player_name','game_date','game_id','points'], errors='ignore').fillna(0)
    y = df['points'].fillna(0)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.12, random_state=42)
    model = XGBRegressor(n_estimators=600, learning_rate=0.03, max_depth=7, n_jobs=-1)
    model.fit(X_train, y_train)
    joblib.dump(model, MODEL_OUT)
    print("xgb saved")

if __name__ == "__main__":
    train()
