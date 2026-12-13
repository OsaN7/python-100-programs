import heapq
import itertools

class TaskQueue:
    def __init__(self):
        self._heap = []
        self._counter = itertools.count()

    def add(self, task, priority):
        heapq.heappush(self._heap, (priority, next(self._counter), task))

    def pop(self):
        return heapq.heappop(self._heap)[2]

    def __len__(self):
        return len(self._heap)

queue = TaskQueue()
queue.add("write report", 2)
queue.add("fix bug", 1)
queue.add("reply to email", 3)
queue.add("deploy", 1)
while queue:
    print(queue.pop())
