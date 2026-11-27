import json
import sys
from pathlib import Path

src = Path(sys.argv[1])
dst = Path(sys.argv[2])

out = []
for line in src.open(encoding="utf-8"):
    line = line.strip()
    if not line:
        continue
    obj = json.loads(line)
    t = obj.get("type")
    data = obj.get("data", {})
    if t == "user/message":
        text = "".join(c.get("text", "") for c in data.get("content", []) if c.get("type") == "text")
        out.append(f"\n\n===== USER (turn {data.get('turn', '?')}) =====\n{text}")
    elif t == "assistant/message":
        msg = data.get("message", {})
        parts = [c.get("text", "") for c in msg.get("content", []) if c.get("type") == "text"]
        if parts:
            out.append(
                f"\n\n===== ASSISTANT (turn {data.get('turn')}, step {data.get('step')}) =====\n"
                + "\n".join(parts)
            )
    elif t == "tool/call":
        name = data.get("name")
        args = data.get("arguments", "")
        cmd = ""
        try:
            a = json.loads(args)
            cmd = a.get("command", "") or a.get("description", "")
        except Exception:
            cmd = args
        out.append(f"\n----- TOOL {name} -----\n{cmd[:2000]}")
    elif t == "tool/result":
        msg = data.get("message", {})
        text = "".join(c.get("text", "") for c in msg.get("content", []) if c.get("type") == "text")
        out.append(f"\n----- RESULT (isError={msg.get('isError')}) -----\n{text[:5000]}")

dst.write_text("\n".join(out), encoding="utf-8")
print(f"{dst}  chars={sum(len(x) for x in out)}")
