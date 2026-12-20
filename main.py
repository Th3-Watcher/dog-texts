"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """Walk. Now. I have been asleep for eleven hours and I am ready to be the main character of this neighborhood again."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
