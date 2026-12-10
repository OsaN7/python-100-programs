"""Add a prefix to every file in a folder.
Usage: python3 080_bulk_rename.py FOLDER PREFIX [--apply]
Without --apply it only prints the plan."""
import sys
from pathlib import Path

folder = Path(sys.argv[1]) if len(sys.argv) > 2 else Path(".")
prefix = sys.argv[2] if len(sys.argv) > 2 else "new_"
apply = "--apply" in sys.argv

for f in sorted(folder.iterdir()):
    if f.is_file():
        print(f"{f.name} -> {prefix}{f.name}")
        if apply:
            f.rename(f.with_name(prefix + f.name))
