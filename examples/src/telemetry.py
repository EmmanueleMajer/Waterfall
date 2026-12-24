"""Educational offline CSV aggregator; not a real monitoring/protection system."""
import csv
import json
import math
import sys
from datetime import datetime
from pathlib import Path

MAX_ROWS = 10000

def compute(path):
    seen = set()
    values = []
    with Path(path).open(encoding="utf-8", newline="") as fp:
        rows = csv.DictReader(fp)
        if rows.fieldnames != ["timestamp", "temperature_c"]:
            raise ValueError("invalid input header")
        for row in rows:
            if len(values) >= MAX_ROWS:
                raise ValueError("record limit exceeded")
            if None in row or not row["timestamp"] or row["temperature_c"] is None:
                raise ValueError("invalid input columns")
            try:
                dt = datetime.fromisoformat(row["timestamp"].replace("Z", "+00:00"))
                value = float(row["temperature_c"])
            except (TypeError, ValueError):
                raise ValueError("invalid record") from None
            if dt.tzinfo is None or dt in seen or not math.isfinite(value) or not -80 <= value <= 80:
                raise ValueError("invalid or duplicate record")
            seen.add(dt)
            values.append(value)
    if not values:
        raise ValueError("empty input")
    return {"count": len(values), "average_c": round(math.fsum(values)/len(values), 2),
            "above_30_c": sum(v > 30 for v in values)}

def main():
    if len(sys.argv) != 2:
        print("usage: telemetry.py CSV", file=sys.stderr)
        return 2
    try:
        print(json.dumps(compute(sys.argv[1]), sort_keys=True))
    except (OSError, ValueError, UnicodeError, csv.Error):
        print("invalid or inaccessible CSV", file=sys.stderr)
        return 2
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
