import json
import tempfile
from pathlib import Path

questions = [
    {"q": "What keyword defines a function in Python?", "a": "def"},
    {"q": "What does len([1, 2, 3]) return?", "a": "3"},
]

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "quiz.json"
    path.write_text(json.dumps(questions))
    loaded = json.loads(path.read_text())

score = 0
for item in loaded:
    if input(item["q"] + " ").strip().lower() == item["a"]:
        score += 1
print(f"Score: {score}/{len(loaded)}")
