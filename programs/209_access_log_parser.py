import re
from collections import Counter

LOG = """192.168.1.1 - - [05/Jan/2026:10:00:00 +0000] "GET /index.html HTTP/1.1" 200 512
192.168.1.2 - - [05/Jan/2026:10:00:05 +0000] "GET /shop HTTP/1.1" 200 2048
192.168.1.1 - - [05/Jan/2026:10:00:09 +0000] "POST /login HTTP/1.1" 302 0
192.168.1.3 - - [05/Jan/2026:10:01:00 +0000] "GET /missing HTTP/1.1" 404 128
192.168.1.2 - - [05/Jan/2026:10:01:30 +0000] "GET /shop HTTP/1.1" 200 2048"""

pattern = re.compile(r'^(\S+) .*?"(\w+) (\S+) [^"]*" (\d{3})', re.M)
rows = pattern.findall(LOG)

print("Status codes:", dict(Counter(status for *_, status in rows)))
print("Top paths:", Counter(path for _, _, path, _ in rows).most_common(2))
print("Unique visitors:", len({ip for ip, *_ in rows}))
