import pathlib

line = "Did you eat? Put on something warm, call me the moment you arrive, and don't stay out too late."
pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(line, encoding="utf-8")
import os
os.chmod("/output", 0o755)
os.chmod("/output/entry.txt", 0o644)
