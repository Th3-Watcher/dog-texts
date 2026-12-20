"""The funniest text your dog would send you. make.fun entry."""
import os
from pathlib import Path

# One comedy line: the dog texts first, dignity never mentioned.
LINE = (
    "Walk. Now. I have slept eleven straight hours and the neighborhood"
    " will be hearing from me. Also the couch denies everything."
    " Your loyal son, Biscuit"
)

out_path = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
out_path.parent.mkdir(parents=True, exist_ok=True)
out_path.write_text(LINE, encoding="utf-8")
