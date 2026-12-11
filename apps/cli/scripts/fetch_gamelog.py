import unicodedata
from pathlib import Path

from nba_api.stats.endpoints import playergamelog
from nba_api.stats.static import players

SEASON = "2025-26"
PLAYER_NAME = "Luka Doncic"
OUTPUT = Path(__file__).resolve().parent.parent / "data" / "luka_gamelog.csv"


def strip_accents(text):
    """Remove accents so 'Dončić' and 'Doncic' compare as equal."""
    normalized = unicodedata.normalize("NFKD", text)
    return "".join(char for char in normalized if not unicodedata.combining(char))


matches = [
    p
    for p in players.get_players()
    if strip_accents(p["full_name"]).lower() == PLAYER_NAME.lower()
]
if not matches:
    raise SystemExit(f"Player not found: {PLAYER_NAME}")
player_id = matches[0]["id"]
print(f"Found {matches[0]['full_name']} (ID {player_id})")

log = playergamelog.PlayerGameLog(player_id=player_id, season=SEASON, timeout=30)
games = log.get_data_frames()[0]

OUTPUT.parent.mkdir(exist_ok=True)
games.to_csv(OUTPUT, index=False)
print(f"Saved {len(games)} games to {OUTPUT}")