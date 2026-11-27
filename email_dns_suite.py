"""Offline reference smoke tests for isolated email DNS protocol stages."""
import ipaddress
import json
import re
from pathlib import Path

def select_spf(records):
    matches = [record for record in records
               if re.match(r"^v=spf1(?: |\Z)", record, re.ASCII | re.IGNORECASE)]
    return "none" if not matches else "selected" if len(matches) == 1 else "permerror"

def spf_dns_outcome(case):
    if case["rcode"] == "NXDOMAIN":
        return "none"
    if case["rcode"] != "NOERROR":
        return "temperror"
    return select_spf(case["txt"])

def lookup_budget(terms):
    counted = {"include", "a", "mx", "ptr", "exists", "redirect"}
    return "permerror" if sum(t.lower() in counted for t in terms) > 10 else "within-limit"

def select_dmarc(records):
    matches = [r for r in records if re.match(r"^v=DMARC1(?:[ \t]*;|\Z)", r)]
    return "none" if not matches else "selected" if len(matches) == 1 else "multiple"

def dkim_key_status(tags):
    return "missing" if "p" not in tags else "revoked" if not tags["p"] else "present"

def spf_ip_syntax(case):
    value = case["value"]
    if "%" in value:
        return "invalid"
    if "/" in value and not re.fullmatch(r"[0-9]+", value.split("/", 1)[1]):
        return "invalid"
    try:
        network = ipaddress.ip_network(value, strict=False)
    except ValueError:
        return "invalid"
    return "valid" if network.version == case["family"] else "invalid"

def dkim_tag_list(record):
    parts = record.split(";")
    if not parts[-1].strip(" \t"):
        parts.pop()
    seen = set()
    for part in parts:
        match = re.fullmatch(r"[ \t]*([A-Za-z][A-Za-z0-9_]*)[ \t]*=[ \t]*[\x20-\x7e\t]*", part)
        if not match or match.group(1) in seen:
            return "invalid"
        seen.add(match.group(1))
    return "valid" if seen else "invalid"

def concatenate_txt(chunks):
    return "".join(chunks)

DATASETS = {
    "spf-txt-chunks.json": (concatenate_txt, "chunks"),
    "dkim-tag-list.json": (dkim_tag_list, "record"),
    "spf-ip-syntax.json": (spf_ip_syntax, None),
    "spf-dns-outcomes.json": (spf_dns_outcome, None),
    "spf.json": (select_spf, "txt"),
    "spf-lookup-budget.json": (lookup_budget, "terms"),
    "dmarc-discovery.json": (select_dmarc, "txt"),
    "dkim-key-tags.json": (dkim_key_status, "tags"),
}

def results():
    for filename, (check, field) in DATASETS.items():
        data = json.loads((Path(__file__).parent / "fixtures" / filename).read_text(encoding="utf-8"))
        for case in data["cases"]:
            yield filename, case["id"], check(case if field is None else case[field]), case["expected"]

def main():
    failures = 0
    for filename, case_id, actual, expected in results():
        ok = actual == expected
        failures += not ok
        print(f"{'PASS' if ok else 'FAIL'} {filename}/{case_id}: {actual}")
    return int(bool(failures))

if __name__ == "__main__":
    raise SystemExit(main())
