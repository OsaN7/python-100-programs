import time

def retry(func, attempts=4, base_delay=0.05):
    for attempt in range(attempts):
        try:
            return func()
        except Exception as error:
            if attempt == attempts - 1:
                raise
            delay = base_delay * 2 ** attempt
            print(f"attempt {attempt + 1} failed ({error}); retrying in {delay:.2f}s")
            time.sleep(delay)

calls = {"n": 0}

def flaky():
    calls["n"] += 1
    if calls["n"] < 3:
        raise ConnectionError("server busy")
    return "success"

print(retry(flaky))
