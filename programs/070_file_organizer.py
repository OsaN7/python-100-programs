"""Group files in a folder by extension.
Usage: python3 070_file_organizer.py FOLDER [--apply]
Without --apply it only prints what it would do."""
import shutil
import sys
from pathlib import Path

folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
apply = "--apply" in sys.argv

for f in folder.iterdir():
    if f.is_file() and f.suffix:
        target = folder / f.suffix[1:].lower()
        print(f"{f.name} -> {target.name}/")
        if apply:
            target.mkdir(exist_ok=True)
            shutil.move(str(f), str(target / f.name))
