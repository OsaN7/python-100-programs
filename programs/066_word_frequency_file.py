import sys
from collections import Counter
from pathlib import Path

path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__)
words = path.read_text(errors="ignore").lower().split()
for word, count in Counter(words).most_common(10):
    print(f"{word}: {count}")
