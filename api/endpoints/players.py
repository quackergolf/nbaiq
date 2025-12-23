# api/endpoints/players.py

from fastapi import APIRouter, Depends
from services.db import get_db
import sqlite3

router = APIRouter(prefix="/players", tags=["Players"])


@router.get("/")
def list_players(limit: int = 50):
    """
    Return a list of NBA players.
    """
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
        SELECT player_id, full_name, team_abbreviation, position
        FROM players
        ORDER BY full_name
        LIMIT ?
    """, (limit,))

    rows = cur.fetchall()
    conn.close()

    return [
        {
            "player_id": r[0],
            "name": r[1],
            "team": r[2],
            "position": r[3]
        }
        for r in rows
    ]


@router.get("/{player_id}")
def get_player(player_id: int):
    """
    Return a single player profile.
    """
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
        SELECT player_id, full_name, team_abbreviation, position, height, weight
        FROM players
        WHERE player_id = ?
    """, (player_id,))

    row = cur.fetchone()
    conn.close()

    if not row:
        return {"error": "Player not found"}

    return {
        "player_id": row[0],
        "name":
