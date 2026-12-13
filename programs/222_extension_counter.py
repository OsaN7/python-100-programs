"""Usage: python3 222_extension_counter.py [FOLDER]"""
import sys
from collections import Counter
from pathlib import Path

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
counts = Counter(
    f.suffix.lower() or "(none)"
    for f in root.rglob("*")
    if f.is_file() and ".git" not in f.parts and ".venv" not in f.parts
)
for ext, n in counts.most_common(10):
    print(f"{ext:10} {n}")
