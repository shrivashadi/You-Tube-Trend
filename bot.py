import json, os, urllib.request

TG = f"https://api.telegram.org/bot{os.environ['BOT_TOKEN']}"
GH = "https://api.github.com/repos/shrivashadi/You-Tube-Trend/actions/workflows/deploy.yml/dispatches"

def call(url, data=None, headers={}):
    body = json.dumps(data).encode() if data else None
    req = urllib.request.Request(url, body, {"Content-Type": "application/json", **headers})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read() or "{}")

offset, pending = 0, False
print("Bot chal raha hai...")
while True:
    for u in call(f"{TG}/getUpdates?timeout=30&offset={offset}")["result"]:
        offset = u["update_id"] + 1
        m = u.get("message")
        if not m:
            continue
        uid, text = m["from"]["id"], m.get("text", "")
        if str(uid) != os.environ["ALLOWED_ID"]:
            reply = f"Not allowed. Your ID: {uid}"
        elif text == "/deploy":
            pending, reply = True, "Pakka? /confirm bhejo"
        elif text == "/confirm" and pending:
            call(GH, {"ref": "main"}, {"Authorization": f"Bearer {os.environ['GH_TOKEN']}"})
            pending, reply = False, "Deploy shuru. GitHub Actions dekho."
        else:
            pending, reply = False, "Command: /deploy"
        call(f"{TG}/sendMessage", {"chat_id": m["chat"]["id"], "text": reply})
