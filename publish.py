"""Publish a Bhatkal month sent out of the Saff app:  python publish.py Saff-Bhatkal-2027-01-09.prtt"""
import datetime
import json
import pathlib
import sys

ORDER = ["FAJR", "SUNRISE", "DHUHR", "ASR", "MAGHRIB", "ISHA"]
root = pathlib.Path(__file__).parent


def stop(why):
    sys.exit(f"Not published: {why}")


table = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
if table.get("kind") != "prayerreminder.timetable" or table.get("schemaVersion") != 2:
    stop("this is not a Saff timetable file")
days = table["days"]
dates = [datetime.date.fromisoformat(day["date"]) for day in days]
if not 29 <= len(days) <= 62 or dates != [dates[0] + datetime.timedelta(i) for i in range(len(days))]:
    stop("the dates must be a whole month with none missing")
for day in days:
    times = [day["times"].get(name, "") for name in ORDER]
    if "" in times or times != sorted(set(times)):
        stop(f"check the times on {day['date']}")

index_path = root / "index.json"
index = json.loads(index_path.read_text(encoding="utf-8"))
tables = index["places"][0]["tables"]
first, last = dates[0].isoformat(), dates[-1].isoformat()
old = next((t for t in tables if t["firstDate"] == first), None)
# A higher revision is what makes phones take a corrected month.
revision = old["revision"] + 1 if old else 1
table.update(placeId="bhatkal-official", placeName="Bhatkal", timeZone="Asia/Kolkata", edited=False, revision=revision)

name = f"bhatkal/{first}.prtt"
(root / "bhatkal").mkdir(exist_ok=True)
(root / name).write_text(json.dumps(table, indent=1), encoding="utf-8", newline="\n")
entry = {"file": name, "firstDate": first, "lastDate": last, "revision": revision}
index["places"][0]["tables"] = sorted([t for t in tables if t is not old] + [entry], key=lambda t: t["firstDate"])
index_path.write_text(json.dumps(index, indent=1) + "\n", encoding="utf-8", newline="\n")
print(f"Ready: {name}, {first} to {last}, revision {revision}. Now commit and push.")
