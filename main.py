import os
from pathlib import Path

LINE = "My free trial is 11 months old and we live together now."

assert 1 <= len(LINE) <= 200

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
