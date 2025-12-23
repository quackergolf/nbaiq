# api/endpoints/predict.py

from fastapi import APIRouter
from pydantic import BaseModel
from services.prediction_engine import predict_player_game

router = APIRouter(prefix="/predict", tags=["Predictions"])


class PredictionRequest(BaseModel):
    player_id: int
    opponent_team: str
    home: bool = True
    quarters: bool = True  # quarter-by-quarter output


@router.post("/player")
def predict_player(req: PredictionRequest):
    """
    Predict player stats for next game.
    """
    prediction = predict_player_game(
        player_id=req.player_id,
        opponent=req.opponent_team,
        is_home=req.home,
        by_quarter=req.quarters
    )

    return {
        "player_id": req.player_id,
        "opponent": req.opponent_team,
        "prediction": prediction
    }
