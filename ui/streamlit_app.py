import streamlit as st
import requests

st.set_page_config(page_title="NBA Predictor", layout="wide")

st.title("🏀 NBA Player Game Predictor")

API_URL = "http://localhost:8000"

player_id = st.text_input("Player ID", "2544")
opponent = st.text_input("Opponent Team Abbreviation", "GSW")

if st.button("Predict"):
    payload = {
        "player_id": player_id,
        "opponent": opponent
    }

    r = requests.post(f"{API_URL}/predict", json=payload)

    if r.status_code == 200:
        st.json(r.json())
    else:
        st.error("Prediction failed")
