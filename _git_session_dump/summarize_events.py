import json
import sys
import collections
from pathlib import Path

p = Path(sys.argv[1])
counts = collections.Counter()
samples = {}
for line in p.open(encoding="utf-8"):
    line = line.strip()
    if not line:
        continue
    obj = json.loads(line)
    t = obj.get("type", "?")
    counts[t] += 1
    if t not in samples:
        samples[t] = obj

print("event counts:")
for t, n in counts.most_common():
    print(f"  {n:6d}  {t}")

print("\nsamples:")
for t, obj in samples.items():
    print(f"--- {t} keys={list(obj.keys())}")
    print(json.dumps(obj, ensure_ascii=False)[:600])
