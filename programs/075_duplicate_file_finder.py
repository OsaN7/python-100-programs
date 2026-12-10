import hashlib
import sys
from collections import defaultdict
from pathlib import Path

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
seen = defaultdict(list)
for f in root.rglob("*"):
    if f.is_file() and ".git" not in f.parts:
        seen[hashlib.md5(f.read_bytes()).hexdigest()].append(f)

for files in seen.values():
    if len(files) > 1:
        print("Duplicates:", *files, sep="\n  ")
