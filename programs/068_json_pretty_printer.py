import json

raw = '{"name": "Asha", "skills": ["python", "git"], "active": true}'
print(json.dumps(json.loads(raw), indent=2, sort_keys=True))
