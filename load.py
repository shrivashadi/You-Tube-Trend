import os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()
url = f"postgresql+psycopg2://postgres:{os.environ['DB_PASSWORD']}@{os.getenv('DB_HOST','localhost')}:5432/youtube"
df = pd.read_csv("clean.csv")
df.to_sql("videos", create_engine(url), if_exists="replace", index=False)
print(len(df), "rows loaded")
df.assign(fetched_at=pd.Timestamp.now(tz="UTC")).to_sql("videos_history", create_engine(url), if_exists="append", index=False)
print("history saved")
