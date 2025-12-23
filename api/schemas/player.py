
from fastapi import APIRouter, HTTPException
from api.services.db import get_db

router = APIRouter(prefix="/players", tags=["Players"])


@router.get("/")
def get_players():
    with get_db() as db:
        rows = db.execute("""
            SELECT player_id, player_name, team_id, team_abbr, position
            FROM players
            ORDER BY player_name
        """).fetchall()

    return [dict(r) for r in rows]


@router.get("/\{player_id\}")
def get_player(player_id: int):
    with get_db() as db:
        row = db.execute("""
            SELECT *
            FROM players
            WHERE player_id = ?
        """, (player_id,)).fetchone()

    if not row:
        raise HTTPException(status_code=404, detail="Player not found"

    return dict(row)


@router.get("/\{player_id\}/recent")
def get_recent_games(player_id: int, limit: int = 10):
    with get_db() as db:
        rows = db.execute("""
            SELECT game_date, minutes, points, rebounds, assists,
                   steals, blocks, turnovers
            FROM player_game_stats
            WHERE player_id = ?
            ORDER BY game_date DESC
            LIMIT ?
        """, (player_id, limit)).fetchall()

    return [dict(r) for r in rows]
