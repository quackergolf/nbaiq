from fastapi import APIRouter
from services.fetch_nba_api import get_today_schedule

router = APIRouter()

@router.get("/today")
def today_schedule():
    games = get_today_schedule()
    return games.to_dict(orient="records")
