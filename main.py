import os, requests
from datetime import datetime, timezone, timedelta

T = os.getenv("BOT_TOKEN")
C = os.getenv("CHANNEL_ID")
K = os.getenv("API_FOOTBALL_KEY")
H = {"x-apisports-key": K}
today = (datetime.now(timezone.utc) + timedelta(hours=1)).strftime("%Y-%m-%d")

leagues = {39:"Premier League", 140:"La Liga", 135:"Serie A", 78:"Bundesliga", 61:"Ligue 1", 40:"Championship"}

def correct_score(home, away):
    strong = ["Manchester City","Arsenal","Liverpool","Real Madrid","Barcelona","Bayern Munich","Paris Saint Germain","Inter","Benfica"]
    if home in strong and away not in strong:
        return "2-0"
    if away in strong and home not in strong:
        return "0-2"
    return "1-1"

msg = f"⚽ WORLD STATS HUB\n📅 {today}\n🔥 Today's Correct Scores\n\n"
found = False

for lid, name in leagues.items():
    try:
        r = requests.get("https://v3.football.api-sports.io/fixtures", headers=H, params={"league":lid,"season":2026,"date":today}, timeout=20)
        games = r.json().get("response", [])
    except Exception as e:
        print(name, e)
        games = []
    if games:
        found = True
        msg += f"--- {name} ---\n"
        for m in games[:8]:
            home = m["teams"]["home"]["name"]
            away = m["teams"]["away"]["name"]
            gh, ga = m["goals"]["home"], m["goals"]["away"]
            if gh is None:
                msg += f"{home} vs {away}\nCorrect Score: {correct_score(home, away)}\n\n"
            else:
                msg += f"{home} {gh}-{ga} {away}\n\n"

if not found:
    msg += "No big league matches today.\nCheck back tomorrow.\n\n"

msg += "Free every day. Share with a football lover.\nJoin: t.me/WorldStatsHub"
print(msg)
res = requests.post(f"https://api.telegram.org/bot{T}/sendMessage", data={"chat_id":C,"text":msg})
print("Telegram:", res.status_code, res.text[:300])
