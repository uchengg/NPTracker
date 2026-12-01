from pathlib import Path
from datetime import datetime, timezone
import json
import re
import requests

CONFIG_PATH = Path(__file__).resolve().parent / "np_config.json"
FETCH_LATEST = True  # False: analyze local snapshots only
if not CONFIG_PATH.is_file():
    raise FileNotFoundError("Create np_config.json beside the notebook and fill in game_id and api_key.")
with CONFIG_PATH.open(encoding="utf-8-sig") as f:
    config = json.load(f)
GAME_ID = str(config["game_id"]).strip()
API_KEY = str(config.get("api_key", "")).strip()
if FETCH_LATEST and (not API_KEY or API_KEY == "YOUR_API_CODE"):
    raise ValueError("Fill in api_key in np_config.json")
if not re.fullmatch(r"[0-9]+", GAME_ID):
    raise ValueError("Expected a numeric game ID")
ROOT = CONFIG_PATH.parent / "neptune_pride" / GAME_ID
SNAPSHOTS = ROOT / "snapshots"
RESULTS = ROOT / "results"
SNAPSHOTS.mkdir(parents=True, exist_ok=True)
RESULTS.mkdir(parents=True, exist_ok=True)
print(SNAPSHOTS.resolve())
if FETCH_LATEST:
    try:
        response = requests.get(
            "https://np.ironhelmet.com/api",
            params={"api_version": "0.1", "game_number": GAME_ID, "code": API_KEY},
            timeout=20,
        )
        if not response.ok:
            raise RuntimeError(f"API HTTP status {response.status_code}")
        data = response.json()
    except requests.RequestException:
        raise RuntimeError("API connection failed") from None
    state = data.get("scanning_data")
    if not isinstance(state, dict) or not all(k in state for k in ("tick", "now", "players", "stars", "startTime", "playerUid")):
        raise ValueError("Missing or invalid scanning_data")
    stamp = datetime.fromtimestamp(state["now"] / 1000, timezone.utc).strftime("%Y-%m-%d_%H-%M-%S_%fZ")
    path = SNAPSHOTS / f"{stamp}_tick_{state['tick']:05d}.json"
    if path.exists():
        if json.loads(path.read_text(encoding="utf-8")) != state:
            raise ValueError("Conflicting snapshot timestamp")
        print("Snapshot already saved:", path)
    else:
        with path.open("x", encoding="utf-8") as f:
            json.dump(state, f, indent=4, ensure_ascii=False)
        print("Saved:", path.resolve())
