# YouTube Trend Analytics
data.json -> clean.py -> PostgreSQL -> Metabase

## Run
Create a .env file with DB_PASSWORD, then:

    docker compose up -d
    pip install -r requirements.txt
    python clean.py
    python load.py

Dashboard: http://localhost:3000
