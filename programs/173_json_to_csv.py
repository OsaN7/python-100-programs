import csv
import io
import json

raw = '[{"name": "Asha", "age": 25}, {"name": "Bikash", "age": 30}]'
rows = json.loads(raw)

out = io.StringIO()
writer = csv.DictWriter(out, fieldnames=rows[0].keys())
writer.writeheader()
writer.writerows(rows)
print(out.getvalue())
