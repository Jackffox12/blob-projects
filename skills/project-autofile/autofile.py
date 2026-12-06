#!/usr/bin/env python3
"""File new Blob chats into projects by the rules in the project_rules table.

A rule {match, project} files a chat created after the rule was made whose title or
folder contains `match` (any case). Chats already in session_projects are never
re-filed (so removing one by hand sticks), but their saved titles are kept current.
Prints one line saying what changed. Usage: autofile.py [--dry-run] [--all] [--skip SESSION_ID]
"""
import json, re, subprocess, sys
from datetime import datetime, timezone

def op(name, payload):
    out = subprocess.run(["blob", "platform", name, "--json", json.dumps(payload)],
                         capture_output=True, text=True)
    if out.returncode != 0:
        sys.exit(f"{name} failed: {out.stderr.strip() or out.stdout.strip()}")
    return json.loads(out.stdout)

def ts(v):
    if isinstance(v, (int, float)):
        return v / 1000
    # Python 3.9's fromisoformat reads only 3 or 6 fraction digits; pad or trim to 6.
    v = re.sub(r"\.(\d+)", lambda m: "." + (m.group(1) + "000000")[:6], v.replace("Z", "+00:00"), count=1)
    return datetime.fromisoformat(v).timestamp()

def all_records(table):
    rows, offset = [], 0
    while True:
        page = op("readTable", {"table": table, "limit": 500, "offset": offset})["records"]
        rows += page
        if len(page) < 500:
            return rows
        offset += 500

dry = "--dry-run" in sys.argv
backfill = "--all" in sys.argv  # also file chats made before the rule
skip = set(sys.argv[sys.argv.index("--skip") + 1].split(",")) if "--skip" in sys.argv else set()

rules = [r for r in all_records("project_rules") if (r.get("match") or "").strip() and (r.get("project") or "").strip()]
rules.sort(key=lambda r: ts(r["created_at"]))
filed = {r["session_id"]: r for r in all_records("session_projects") if r.get("session_id")}
sessions = op("listSessions", {"limit": 200})["sessions"]

changes, made, renamed = [], [], 0
for s in sessions:
    sid, title = s["id"], (s.get("title") or "").strip()
    if sid in skip or s.get("archivedAt"):
        continue
    rec = filed.get(sid)
    if rec:
        if title and rec.get("project") and title != rec.get("title"):
            changes.append({"op": "change", "table": "session_projects", "id": rec["id"], "values": {"title": title}})
            renamed += 1
        continue
    hay = (title + "\n" + (s.get("workingDirectory") or "")).lower()
    for r in rules:
        if (backfill or ts(s["createdAt"]) >= ts(r["created_at"])) and r["match"].strip().lower() in hay:
            changes.append({"op": "create", "table": "session_projects", "values": {
                "project": r["project"].strip(), "title": title or "Untitled session",
                "computer_id": s["computerId"], "session_id": sid}})
            made.append(f'"{title}" -> {r["project"].strip()}')
            break

if changes and not dry:
    for i in range(0, len(changes), 100):
        op("writeRecords", {"changes": changes[i:i + 100]})
print(("Would file" if dry else "Filed") + f" {len(made)}: " + ("; ".join(made) or "none") + f". Titles updated: {renamed}.")
