import re

text = "Meetings on 2026-01-05, 12/03/2026 and 5 March 2026."
months = ("January|February|March|April|May|June|July|August|"
          "September|October|November|December")
patterns = {
    "ISO": r"\b\d{4}-\d{2}-\d{2}\b",
    "Slash": r"\b\d{1,2}/\d{1,2}/\d{4}\b",
    "Long": rf"\b\d{{1,2}} (?:{months}) \d{{4}}\b",
}
for name, pattern in patterns.items():
    print(name, re.findall(pattern, text))
