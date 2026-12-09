"""One human-proof sentence, written to entry.txt."""

from pathlib import Path
import os

SENTENCE = "I once argued with my toaster for twenty minutes about whether the bread was done, and the toaster won."

out = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(SENTENCE + "\n", encoding="utf-8")
print(SENTENCE)
