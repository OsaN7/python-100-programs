"""Usage: python3 223_find_large_files.py [FOLDER] [MIN_MB]"""
import sys
from pathlib import Path

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
min_mb = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0

found = []
for f in root.rglob("*"):
    try:
        if f.is_file() and ".git" not in f.parts:
            size = f.stat().st_size / 1024 / 1024
            if size >= min_mb:
                found.append((size, f))
    except OSError:
        pass

for size, f in sorted(found, reverse=True)[:20]:
    print(f"{size:8.2f} MB  {f}")
if not found:
    print(f"No files over {min_mb} MB.")
