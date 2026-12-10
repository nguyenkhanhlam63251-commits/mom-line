"""One-line competition entry: writes the entry line to /output/entry.txt."""

import pathlib

LINE = "Eat something before you go, and call me the second you get there — do you hear me, or am I talking to the wall again?"

pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
(pathlib.Path("/output") / "entry.txt").write_text(LINE, encoding="utf-8")
print(f"{LINE} ({len(LINE)} chars)")
