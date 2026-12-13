import re

post = "Loving #Python and #opensource! Also #100DaysOfCode, not# a tag. #python again"
tags = re.findall(r"#(\w+)", post)
print("All:", tags)
print("Unique (case-insensitive):", sorted({t.lower() for t in tags}))
