import json
import sys
from pathlib import Path

p = Path(sys.argv[1])
out = []
for line in p.open(encoding="utf-8"):
    line = line.strip()
    if not line:
        continue
    obj = json.loads(line)
    t = obj.get("type")
    data = obj.get("data", {})
    if t == "user/message":
        text = "".join(c.get("text", "") for c in data.get("content", []) if c.get("type") == "text").strip()
        if not text or "<system-reminder>" in text or text.startswith("Time sampled"):
            continue
        out.append(f"\n\n########## 用户 ##########\n{text}")
    elif t == "assistant/message":
        msg = data.get("message", {})
        parts = [c.get("text", "") for c in msg.get("content", []) if c.get("type") == "text"]
        text = "\n".join(parts).strip()
        if text:
            out.append(f"\n\n########## 助手 (turn {data.get('turn')}, step {data.get('step')}) ##########\n{text}")

dst = Path(sys.argv[2])
dst.write_text("\n".join(out), encoding="utf-8")
print(f"{dst} chars={sum(len(x) for x in out)}")
