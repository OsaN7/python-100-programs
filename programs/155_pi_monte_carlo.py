import random

samples = 1_000_000
inside = sum(1 for _ in range(samples)
             if random.random() ** 2 + random.random() ** 2 <= 1)
print(f"Estimated pi after {samples:,} samples: {4 * inside / samples:.4f}")
