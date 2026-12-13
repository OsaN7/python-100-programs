SAMPLE = """
# database settings
DB_HOST=localhost
DB_PORT = 5432
APP_NAME="My App"
EMPTY=
"""

def parse_env(text):
    values = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip().strip("\"'")
    return values

print(parse_env(SAMPLE))
