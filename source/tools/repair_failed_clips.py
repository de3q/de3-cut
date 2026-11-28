"""Reset failed clips so they can be re-rendered after the 2.0.1 fix.

Run once on the user's real database (app must be closed):
    python tools\\repair_failed_clips.py
"""
import json
import os
import sqlite3
from pathlib import Path

DB = Path(os.environ.get("DE3_DB") or (Path(os.environ["APPDATA"]) / "de3cut" / "de3cut.db"))
print("db:", DB)
if not DB.is_file():
    raise SystemExit("database not found")

con = sqlite3.connect(DB)
con.row_factory = sqlite3.Row
rows = list(con.execute("select id, project_id, status, error from clips"))
failed = [row for row in rows if row["status"] == "error"]
print(f"clips: {len(rows)}, failed: {len(failed)}")

with con:
    for row in failed:
        print("  reset", row["id"], row["project_id"], (row["error"] or "")[:80])
        con.execute("update clips set status='pending', error=NULL where id=?", (row["id"],))
    projects = {row["project_id"] for row in failed}
    for pid in projects:
        con.execute(
            "update projects set status='queued', stage='Готов к повтору', progress=0, error=NULL "
            "where id=? and status='error'", (pid,))
print("done:", len(failed), "clips reset, projects:", len(projects))
