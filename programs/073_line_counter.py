import sys
from pathlib import Path

path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__)
lines = path.read_text(errors="ignore").splitlines()
print(f"{path.name}: {len(lines)} lines, {sum(1 for l in lines if not l.strip())} blank")
