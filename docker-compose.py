version: '3.9'

services:
  api:
    container_name: nba_api
    build:
      context: .
      dockerfile: Dockerfile
    ports:
      - "8000:8000"
    env_file:
      - .env
    volumes:
      - ./data:/app/data
      - ./models:/app/models
      - ./services:/app/services
    command: uvicorn api.main:app --host 0.0.0.0 --port 8000 --reload
    depends_on:
      - db

  streamlit:
    container_name: nba_ui
    build:
      context: .
      dockerfile: Dockerfile
    ports:
      - "8501:8501"
    env_file:
      - .env
    volumes:
      - ./data:/app/data
      - ./models:/app/models
      - ./services:/app/services
      - ./ui:/app/ui
    command: streamlit run ui/streamlit_app.py --server.port 8501 --server.address 0.0.0.0
    depends_on:
      - api

  db:
    container_name: nba_db
    image: nouchka/sqlite3
    volumes:
      - ./data/db:/data
    restart: unless-stopped
