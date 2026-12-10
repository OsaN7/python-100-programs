import time
from contextlib import contextmanager

@contextmanager
def stopwatch(label):
    start = time.perf_counter()
    try:
        yield
    finally:
        print(f"{label}: {time.perf_counter() - start:.4f}s")

with stopwatch("sum of a million numbers"):
    sum(range(1_000_000))
