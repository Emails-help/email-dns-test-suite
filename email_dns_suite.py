"""Offline SPF record-selection reference and fixture runner."""
import json
import re
from pathlib import Path

def select_spf(records):
    matches = [record for record in records
               if re.match(r"^v=spf1(?: |$)", record, re.ASCII | re.IGNORECASE)]
    return "none" if not matches else "selected" if len(matches) == 1 else "permerror"

def main():
    data = json.loads((Path(__file__).parent / "fixtures/spf.json").read_text(encoding="utf-8"))
    failures = 0
    for case in data["cases"]:
        actual = select_spf(case["txt"])
        ok = actual == case["expected"]
        failures += not ok
        print(f"{'PASS' if ok else 'FAIL'} {case['id']}: {actual}")
    return int(bool(failures))

if __name__ == "__main__":
    raise SystemExit(main())
