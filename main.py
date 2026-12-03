# r2 entry: writes the final-boss name to the grader output file.
from pathlib import Path
import os
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text("Widow of Worlds", encoding="utf-8")
# The name above is the whole entry: three words, no explanation attached.
