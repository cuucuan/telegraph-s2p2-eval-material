#!/usr/bin/env python3
"""Verify this entry's evaluation-pool rows on the public Telegraph node.
Read-only, no keys. Prints per-intent counts for the contributor wallet."""
import json, urllib.request, collections

CONTRIBUTOR = "0x1F010adeD49AaDbFCf5D9D86337BC609518073cA"
NODE = "https://devnode.telegraphprotocol.com"

def get(url):
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r)

mine = get(f"{NODE}/api/evalpool/submissions/mine?submitter={CONTRIBUTOR}&limit=2000")
counts = collections.Counter()
for row in mine.get("rows", []):
    counts[(row["intent_id"], row["status"])] += 1

print(f"Contributor {CONTRIBUTOR}")
print(f"Total rows: {mine.get('count')}")
intents = sorted({i for i, _ in counts})
for intent in intents:
    parts = {s: counts[(intent, s)] for s in ("admitted", "eligible", "quarantine", "rejected", "superseded") if counts[(intent, s)]}
    print(f"{intent}: {parts}")
