import json, re
import pandas as pd

with open("data.json", encoding="utf-8") as f:
    raw = json.load(f)

# agar list kisi key ke andar hai, jaise "videos"
if isinstance(raw, dict):
    raw = raw.get("videos") or raw.get("results") or raw.get("items") or raw

df = pd.json_normalize(raw)
print("Columns:", list(df.columns))

def to_number(x):
    s = str(x).upper().replace(",", "")
    m = re.search(r"([\d.]+)\s*([KMB]?)\b", s)
    if not m:
        return None
    mult = {"": 1, "K": 1e3, "M": 1e6, "B": 1e9}[m.group(2)]
    return int(float(m.group(1)) * mult)

df = df.drop_duplicates(subset=[c for c in ["url", "title"] if c in df] or None)

if "title" in df:
    df["title"] = df["title"].str.strip()
    df = df.dropna(subset=["title"])

if "views" in df:
    df["views"] = df["views"].apply(to_number).astype("Int64")

df.to_csv("clean.csv", index=False)
print(len(df), "rows saved")