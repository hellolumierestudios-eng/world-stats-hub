import os, json, requests
from datetime import datetime, timezone, timedelta

T = os.getenv("BOT_TOKEN")
C = os.getenv("CHANNEL_ID")
today = (datetime.now(timezone.utc) + timedelta(hours=1)).strftime("%Y-%m-%d")

with open("scores.json") as f:
    data = json.load(f)

matches = data.get("matches", [])
msg = f"⚽ WORLD STATS HUB\n📅 {today}\n🔥 Today's Correct Scores\n\n"
league = ""

for m in matches:
    if m["league"] != league:
        league = m["league"]
        msg += f"--- {league} ---\n"
    msg += f"{m['home']} vs {m['away']} ({m['time']})\n"
    msg += f"Correct Score: {m['predH']}-{m['predA']}\n"
    msg += f"Other: {m['alt1']}, {m['alt2']}\n\n"

if not matches:
    msg += "No matches today.\n\n"

msg += "Free every day. Share with a football lover.\nJoin: t.me/WorldStatsHub"
print(msg)
res = requests.post(f"https://api.telegram.org/bot{T}/sendMessage", data={"chat_id":C,"text":msg})
print("Telegram:", res.status_code, res.text[:300])
