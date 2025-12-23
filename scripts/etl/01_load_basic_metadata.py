# minimal script to create database and load teams + players (uses nba_api)
import sqlite3
import pandas as pd
from nba_api.stats.static import teams, players

DB_PATH = "data/db/nba_stats.db"

def connect():
    conn = sqlite3.connect(DB_PATH)
    return conn

def load_teams(conn):
    t = teams.get_teams()
    df = pd.DataFrame(t)
    df = df.rename(columns={'id':'team_id','full_name':'team_name','abbreviation':'team_abbr'})
    df[['team_id','team_name','team_abbr','city','conference','division']].to_sql('teams', conn, if_exists='replace', index=False)
    print("teams loaded")

def load_players(conn):
    p = players.get_players()
    df = pd.DataFrame(p)
    df = df.rename(columns={'id':'player_id','full_name':'player_name','is_active':'active'})
    df[['player_id','player_name','active']].to_sql('players', conn, if_exists='replace', index=False)
    print("players loaded")

if __name__ == "__main__":
    conn = connect()
    load_teams(conn)
    load_players(conn)
    conn.close()
