import json
from datetime import date, datetime

class Encoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, (date, datetime)):
            return obj.isoformat()
        if isinstance(obj, set):
            return sorted(obj)
        return super().default(obj)

data = {"when": date(2026, 1, 5), "tags": {"b", "a"}}
text = json.dumps(data, cls=Encoder, indent=2)
print(text)
print(json.loads(text))
