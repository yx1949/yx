from compression import zstd
from pathlib import Path

base = Path(r"D:\Deepseek\Harness\.dsh\sessions\--C-Users-PC-Desktop-git--")
out = Path(r"C:\Users\PC\Desktop\打扫卫生脚本\_git_session_dump")
out.mkdir(parents=True, exist_ok=True)

for d in sorted(base.iterdir()):
    if not d.is_dir():
        continue
    f = d / "session.v4.jsonl.zstd"
    if not f.exists():
        continue
    dst = out / f"{d.name}.jsonl"
    with zstd.ZstdFile(f, "rb") as src, dst.open("wb") as w:
        while chunk := src.read(1 << 20):
            w.write(chunk)
    print(f"{d.name}: {f.stat().st_size} -> {dst.stat().st_size} bytes")
