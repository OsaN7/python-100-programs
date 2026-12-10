from collections import Counter

log = """2026-01-01 INFO started
2026-01-01 ERROR disk full
2026-01-02 WARNING slow response
2026-01-02 ERROR timeout
2026-01-03 INFO finished"""

levels = Counter(line.split()[1] for line in log.splitlines())
for level, count in levels.items():
    print(f"{level}: {count}")
