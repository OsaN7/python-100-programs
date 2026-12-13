class HashTable:
    def __init__(self, buckets=8):
        self.buckets = [[] for _ in range(buckets)]

    def _bucket(self, key):
        return self.buckets[hash(key) % len(self.buckets)]

    def put(self, key, value):
        bucket = self._bucket(key)
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))

    def get(self, key, default=None):
        for k, v in self._bucket(key):
            if k == key:
                return v
        return default

    def delete(self, key):
        bucket = self._bucket(key)
        bucket[:] = [(k, v) for k, v in bucket if k != key]

table = HashTable()
table.put("name", "Asha")
table.put("city", "Pokhara")
table.put("name", "Asha Rai")
table.delete("city")
print(table.get("name"), table.get("city", "missing"))
