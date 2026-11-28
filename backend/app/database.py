"""Local snapshot cache; no user transcripts or recordings are persisted."""
import json, os, sqlite3, time
from pathlib import Path
def connect():
    path = Path(os.getenv("KISAN_DB_PATH", "/tmp/kisan-awaaz.sqlite3"))
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path, timeout=5)
    db.execute("CREATE TABLE IF NOT EXISTS snapshots (crop TEXT PRIMARY KEY, body TEXT NOT NULL, saved REAL NOT NULL)")
    return db
def get(crop, max_age=21600):
    with connect() as db:
        row = db.execute("SELECT body,saved FROM snapshots WHERE crop=?", (crop,)).fetchone()
    if row and time.time()-row[1] <= max_age:
        return json.loads(row[0])
def put(crop, body):
    with connect() as db:
        db.execute("INSERT OR REPLACE INTO snapshots VALUES (?,?,?)",(crop,json.dumps(body),time.time()))
