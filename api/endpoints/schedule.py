# api/endpoints/schedule.py

from fastapi import APIRouter
from services.db import get_db

router = APIRouter(prefix="/schedule", tags=["Schedule"])


@router.get("/upcoming")
def upcoming_games(limit: int = 10):
    """
    Get upcoming NBA games.
    """
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
        SELECT game_id, game_date, home_team, away_team
        FROM schedule
        WHERE game_date >= DATE('now')
        ORDER BY game_date
        LIMIT ?
    """, (limit,))

    rows = cur.fetchall()
    conn.close()

    return [
        {
            "game_id": r[0],
            "date": r[1],
            "home_team": r[2],
            "away_team": r[3]
        }
        for r in rows
    ]
