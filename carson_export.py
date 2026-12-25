import csv
import json
from pathlib import Path

folder = Path(__file__).resolve().parent

fields = [
    "timestamp", "temperature", "humidity", "pressure",
    "noise", "pm1", "pm2_5", "pm10"
]

rows = {}

with (folder / "carson_incoming.jsonl").open() as source:
    for line in source:
        if not line.endswith("\n"):
            continue

        message = json.loads(line)
        timestamp = message["timestamp"]
        row = {"timestamp": timestamp}

        for sensor in fields[1:]:
            row[sensor] = message["readings"].get(sensor, "")

        rows[timestamp] = row

if not rows:
    raise SystemExit("No complete readings. CSV unchanged.")

temporary = folder / "carson_wireless.tmp"

with temporary.open("w", newline="") as output:
    writer = csv.DictWriter(output, fieldnames=fields)
    writer.writeheader()

    for timestamp in sorted(rows):
        writer.writerow(rows[timestamp])

temporary.replace(folder / "carson_wireless.csv")

print(f"Exported {len(rows)} readings to carson_wireless.csv")
