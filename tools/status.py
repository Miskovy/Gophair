"""Locate the next research note and check handoff consistency. No writes."""
from pathlib import Path
import csv
import re
import sys

root = Path(__file__).resolve().parents[1]
with (root / "QUEUE.tsv").open(encoding="utf-8", newline="") as f:
    tasks = list(csv.DictReader(f, delimiter="\t"))
ids = [t["ID"] for t in tasks]
if not ids or len(set(ids)) != len(ids):
    sys.exit("The queue must contain unique task IDs.")
errors = []
records = {}
for task in tasks:
    key = task["ID"]
    if not (root / task["Brief"]).is_file():
        errors.append("Missing brief for " + key)
    path = root / "notes" / (key + ".md")
    if not path.exists():
        records[key] = "OPEN"
        continue
    note = path.read_text(encoding="utf-8").strip()
    first = note.split("\n", 1)[0]
    valid = re.fullmatch(r"# " + re.escape(key) + r" \| (DONE|ACTIVE|BLOCKED|DEFERRED)", first)
    if not valid:
        errors.append("Invalid note heading in " + path.name)
        records[key] = "ACTIVE"
        continue
    records[key] = valid.group(1)
    if records[key] in {"DONE", "DEFERRED"}:
        for field in ["Question", "Finding", "Evidence", "Limits", "Handoff"]:
            part = re.search(r"^## " + field + r"\s*$(.*?)(?=^## |\Z)", note, re.M | re.S)
            if not part or not part.group(1).strip():
                errors.append(f"{key} lacks {field}")
        if "Replace this row" in note:
            errors.append("Unfilled evidence template in " + key)
for path in (root / "notes").glob("*.md"):
    if path.stem not in records:
        errors.append("Unknown note ID in " + path.name)
active = next((t for t in tasks if records[t["ID"]] not in {"DONE", "DEFERRED"}), None)
key = active["ID"] if active else "END"
state = (root / "STATE.md").read_text(encoding="utf-8")
if re.findall(r"^Current = (\S+)$", state, re.M) != [key]:
    errors.append("Reconcile STATE.md with the evidence. Expected Current = " + key)
print(f"{len(tasks)} items | {list(records.values()).count('DONE')} done | "
      f"{list(records.values()).count('DEFERRED')} deferred")
if active:
    print(key, records[key], "-", active["Question"])
    print("Read STATE.md and", active["Brief"])
    print("Deliverable -", active["Deliverable"])
    print("Note - notes/" + key + ".md")
else:
    print("All items closed. Review deferred evidence before any implementation claim.")
if errors:
    sys.exit("\n".join(errors))
print("Checkpoint consistent. Research quality requires separate review.")
