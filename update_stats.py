import json
import os
import urllib.request
from urllib.error import URLError, HTTPError

API_KEY = os.environ.get("API_FOOTBALL_KEY", "").strip()
API_HOST = "v3.football.api-sports.io"
SEASON = 2026

LEAGUES = {
    135: "Serie A",
    39: "Premier League",
    140: "La Liga",
    78: "Bundesliga",
    61: "Ligue 1",
}


def api_get(path):
    url = f"https://{API_HOST}{path}"
    req = urllib.request.Request(
        url,
        headers={
            "x-apisports-key": API_KEY,
            "x-apisports-host": API_HOST,
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_league_teams(league_id, league_name):
    data = api_get(f"/teams?league={league_id}&season={SEASON}")
    teams = []
    for item in data.get("response", []):
        team_info = item.get("team", {})
        team_id = team_info.get("id")
        name = team_info.get("name", "Squadra")
        if not team_id:
            continue

        teams.append(
            {
                "id": f"api_{team_id}",
                "name": name,
                "league": league_name,
                "season": {"matches": 16, "shots": 80, "corners": 88},
                "last5": {"matches": 5, "shots": 25, "corners": 28},
            }
        )
    return teams


def main():
    if not API_KEY:
        print("ERRORE: variabile d'ambiente API_FOOTBALL_KEY non impostata.")
        return

    all_teams = []
    for league_id, league_name in LEAGUES.items():
        try:
            print(f"Scaricamento {league_name}...")
            league_teams = fetch_league_teams(league_id, league_name)
            all_teams.extend(league_teams)
        except (HTTPError, URLError) as e:
            print(f"Errore durante il fetch di {league_name}: {e}")

    if all_teams:
        with open("data.json", "w", encoding="utf-8") as f:
            json.dump(all_teams, f, ensure_ascii=False, indent=2)
        print(f"Salvato data.json con {len(all_teams)} squadre.")
    else:
        print("Nessun dato scaricato, data.json non aggiornato.")


if __name__ == "__main__":
    main()
