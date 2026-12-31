from datetime import datetime, timedelta
from math import fsum, isfinite

def analyze(data):
    gap = data["gapHours"]
    if type(gap) not in (int,float) or not isfinite(gap) or not 0 < gap < 8760:
        raise ValueError("gapHours must be greater than zero and less than 8760")
    hour = timedelta(hours=1)
    readings = []
    for stamp, amount in data["readings"]:
        moment = datetime.fromisoformat(stamp)
        if moment.utcoffset() is None or type(amount) not in (int,float) or not isfinite(amount) or not 0 <= amount <= 10000:
            raise ValueError("Invalid rainfall reading")
        readings.append((moment, amount))
    if len({moment for moment, _ in readings}) != len(readings):
        raise ValueError("Duplicate timestamp")
    events = []
    for moment, amount in sorted(readings):
        if not amount:
            continue
        if not events or (moment - events[-1][-1][0]) / hour >= gap:
            events.append([])
        events[-1].append((moment, amount))
    storms = []
    for event in events:
        start, end = event[0][0], event[-1][0]
        amounts = [amount for _, amount in event]
        storms.append({
            "start": start.isoformat(),
            "end": end.isoformat(),
            "mm": fsum(amounts),
            "durationHours": round((end - start) / hour, 12),
            "wetReadings": len(amounts),
            "peakReadingMm": max(amounts),
        })
    return {"events": len(storms), "totalMm": round(fsum(item["mm"] for item in storms), 4), "storms": storms}

if __name__ == "__main__":
    import json
    from pathlib import Path
    import sys
    try:
        path, = sys.argv[1:]
        result = analyze(json.loads(Path(path).read_text(encoding="utf-8-sig")))
        print(json.dumps(result, ensure_ascii=True, allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError) as error:
        print(f"Invalid input: {error}", file=sys.stderr)
        sys.exit(2)
