# api/main.py

from fastapi import FastAPI
from api.endpoints import players, schedule, predict

app = FastAPI(title="NBA Predictor API")

app.include_router(players.router)
app.include_router(schedule.router)
app.include_router(predict.router)


@app.get("/")
def root():
    return {"status": "NBA Predictor API running"}
