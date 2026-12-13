import uuid

print("Random:", uuid.uuid4())
first = uuid.uuid5(uuid.NAMESPACE_DNS, "example.com")
second = uuid.uuid5(uuid.NAMESPACE_DNS, "example.com")
print("Name-based:", first)
print("Same name gives same UUID:", first == second)
