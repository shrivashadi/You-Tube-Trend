import json, os, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone

def api(path, **params):
    url = f"https://www.googleapis.com/youtube/v3/{path}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"X-Goog-Api-Key": os.environ["YOUTUBE_API_KEY"]})
    with urllib.request.urlopen(req) as r:
        return json.load(r)

after = (datetime.now(timezone.utc) - timedelta(days=30)).strftime("%Y-%m-%dT%H:%M:%SZ")
found = api("search", part="id", q="raspberry pi projects", type="video",
            order="viewCount", publishedAfter=after, maxResults=50)
ids = ",".join(i["id"]["videoId"] for i in found["items"])
details = api("videos", part="snippet,statistics", id=ids)

videos = [{
    "title": v["snippet"]["title"],
    "channel": v["snippet"]["channelTitle"],
    "views": int(v["statistics"].get("viewCount", 0)),
    "upload_date": v["snippet"]["publishedAt"][:10],
    "link": f"https://www.youtube.com/watch?v={v['id']}",
} for v in details["items"]]

with open("data.json", "w", encoding="utf-8") as f:
    json.dump(videos, f, ensure_ascii=False, indent=2)
print(len(videos), "videos fetched")
