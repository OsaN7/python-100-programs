import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    f = Path(tmp) / "sample.txt"
    f.write_text("I like cats. Cats are great.")
    f.write_text(f.read_text().replace("cats", "dogs").replace("Cats", "Dogs"))
    print(f.read_text())
