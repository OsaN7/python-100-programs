import time

class TokenBucket:
    def __init__(self, capacity, refill_per_second, clock=time.monotonic):
        self.capacity = capacity
        self.refill = refill_per_second
        self.clock = clock
        self.tokens = capacity
        self.last = clock()

    def allow(self):
        now = self.clock()
        self.tokens = min(self.capacity, self.tokens + (now - self.last) * self.refill)
        self.last = now
        if self.tokens >= 1:
            self.tokens -= 1
            return True
        return False

fake_time = [0.0]
bucket = TokenBucket(capacity=3, refill_per_second=1, clock=lambda: fake_time[0])
for second in (0, 0, 0, 0, 1, 1, 5):
    fake_time[0] = second
    print(f"t={second}s allowed: {bucket.allow()}")
