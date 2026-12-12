from pathlib import Path
import json
import subprocess
import sys
from app import analyze

root = Path(__file__).resolve().parent
spec = json.loads((root / "check.json").read_text(encoding="utf-8"))
command = [sys.executable if item == "{python}" else item for item in spec["command"]]
result = subprocess.run([*command, "sample.json"], cwd=root, check=True, capture_output=True, text=True)
report = json.loads(result.stdout)
assert all(report[key] == value for key, value in spec["expected"].items()), report
invalid = subprocess.run([*command, "check.json"], cwd=root, capture_output=True, text=True)
assert invalid.returncode == 2 and invalid.stderr, "Malformed input was accepted"
assert report["storms"][0]["wetReadings"] == 2
assert report["storms"][0]["durationHours"] == 2
assert report["storms"][0]["peakReadingMm"] == 3.5

# These readings are one hour apart. The configured gap is a little longer.
readings = [["2026-11-11T03:00:00+02:00", 0.1], ["2026-11-11T00:00:00Z", 0.2]]
assert len(analyze({"gapHours": 1.00000000001, "readings": readings})["storms"]) == 1
assert len(analyze({"gapHours": 1, "readings": readings})["storms"]) == 2
assert analyze({"gapHours": 1, "readings": [["2026-11-11T00:00:00Z", 0]]})["storms"] == []
print("Sample, mixed offsets, exact gap, dry input, and invalid input checks passed.")
