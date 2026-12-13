import re
import unicodedata

def slugify(text):
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")

print(slugify("Hello, World! Café déjà vu"))
print(slugify("  Python 100 Programs  "))
