from collections import deque

class Queue:
    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        return self._items.popleft()

    def __len__(self):
        return len(self._items)

q = Queue()
for x in ("a", "b", "c"):
    q.enqueue(x)
print(q.dequeue(), len(q))
