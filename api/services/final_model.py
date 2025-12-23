
import joblib
from pathlib import Path
from tensorflow.keras.models import load_model

# Paths to saved models
DL_MODEL_PATH = Path("models/dl_checkpoints/final_model.keras")
XGB_PTS_PATH = Path("models/xgb_pts.joblib")
XGB_REB_PATH = Path("models/xgb_reb.joblib")
SCALER_PATH = Path("models/scaler.joblib"

# Load models
LSTM_MODEL = load_model(DL_MODEL_PATH)
XGB_PTS = joblib.load(XGB_PTS_PATH)
XGB_REB = joblib.load(XGB_REB_PATH)
SCALER = joblib.load(SCALER_PATH)

# Ensemble weights (example)
ENSEMBLE_WEIGHTS = \{
    "lstm": 0.6,
    "xgb": 0.4
}
