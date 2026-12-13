"""Usage: python3 221_folder_size_report.py [FOLDER]"""
import sys
from pathlib import Path

def human(n):
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.1f} {unit}"
        n /= 1024

def folder_size(path):
    total = 0
    for f in path.rglob("*"):
        try:
            if f.is_file():
                total += f.stat().st_size
        except OSError:
            pass
    return total

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
sizes = {p.name: folder_size(p) for p in root.iterdir() if p.is_dir() and p.name != ".git"}
for name, size in sorted(sizes.items(), key=lambda item: -item[1]):
    print(f"{human(size):>10}  {name}")
