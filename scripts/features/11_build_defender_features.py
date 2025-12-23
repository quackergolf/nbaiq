from services.defender_matchups import compute_and_store_for_games, get_conn
# wrapper to compute for all games in season
if __name__ == "__main__":
    conn = get_conn()
    game_ids = [row[0] for row in conn.execute("SELECT DISTINCT game_id FROM player_game_stats").fetchall()]
    compute_and_store_for_games(game_ids, conn)
    conn.close()
    print("defender features computed")
