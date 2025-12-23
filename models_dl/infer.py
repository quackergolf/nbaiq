# models_dl/infer.py

import joblib
import numpy as np
from tensorflow.keras.models import load_model

MODEL_PATH = "models/dl_checkpoints/final_model.keras"
SCALER_PATH = "models/dl_checkpoints/scaler.joblib"

class LSTMPredictor:
    def __init__(self):
        self.model = load_model(MODEL_PATH)
        self.scaler = joblib.load(SCALER_PATH)

    def predict(self, recent_games: np.ndarray):
        """
        recent_games shape:
        (sequence_length, num_features)
        """

        scaled = self.scaler.transform(recent_games)
        scaled = np.expand_dims(scaled, axis=0)

        prediction = self.model.predict(scaled, verbose=0)
        return float(prediction[0][0])
