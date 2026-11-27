import json
import sys
from pathlib import Path

p = Path(sys.argv[1])
limit = int(sys.argv[2]) if len(sys.argv) > 2 else 3
for i, line in enumerate(p.open(encoding="utf-8")):
    if i >= limit:
        break
    line = line.strip()
    if not line:
        continue
    obj = json.loads(line)
    print(f"--- line {i} keys={list(obj.keys())}")
    print(json.dumps(obj, ensure_ascii=False)[:1200])
