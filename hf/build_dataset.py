#!/usr/bin/env python3
"""Build the Hugging Face copy of the corpus: one JSONL file per track under OUT.

Records are the corpus records, in ascending id order, with two changes made for a typed
loader: grammar `expect.must_contain` is written as a list of groups (a plain substring
becomes a group of one; a synonym group stays a group), and each grammar record carries
`gold`, the text of cases/grammar/gold/<id>.ilang. Everything else is byte for byte the
corpus field. Standard library only.
"""
import glob, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "hf", "out")
def records(track):
    rows = []
    for f in sorted(glob.glob(os.path.join(ROOT, "cases", track, "*.jsonl"))):
        with open(f, encoding="utf-8") as fh:
            rows += [json.loads(l) for l in fh.read().split("\n") if l]
    return sorted(rows, key=lambda r: r["id"])
def pin():
    with open(os.path.join(ROOT, "vendor", "PIN"), encoding="utf-8") as fh:
        for l in fh:
            if l.startswith("commit "): return l.split()[1]
os.makedirs(OUT, exist_ok=True)
counts = {}
for track in ("grammar", "exec", "judge"):
    rows = records(track)
    if track == "grammar":
        for r in rows:
            with open(os.path.join(ROOT, "cases", "grammar", "gold", r["id"] + ".ilang"), encoding="utf-8") as fh:
                r["gold"] = fh.read()
            r["expect"]["must_contain"] = [g if isinstance(g, list) else [g] for g in r["expect"]["must_contain"]]
    with open(os.path.join(OUT, track + ".jsonl"), "w", encoding="utf-8", newline="\n") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    counts[track] = len(rows)
print(json.dumps({"counts": counts, "spec_pin": pin()}))
