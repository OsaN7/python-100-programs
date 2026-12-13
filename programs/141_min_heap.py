class MinHeap:
    def __init__(self):
        self.data = []

    def push(self, item):
        self.data.append(item)
        i = len(self.data) - 1
        while i > 0 and self.data[(i - 1) // 2] > self.data[i]:
            parent = (i - 1) // 2
            self.data[parent], self.data[i] = self.data[i], self.data[parent]
            i = parent

    def pop(self):
        if not self.data:
            raise IndexError("pop from empty heap")
        self.data[0], self.data[-1] = self.data[-1], self.data[0]
        smallest = self.data.pop()
        i = 0
        while True:
            left, right, small = 2 * i + 1, 2 * i + 2, i
            if left < len(self.data) and self.data[left] < self.data[small]:
                small = left
            if right < len(self.data) and self.data[right] < self.data[small]:
                small = right
            if small == i:
                break
            self.data[i], self.data[small] = self.data[small], self.data[i]
            i = small
        return smallest

heap = MinHeap()
for n in [5, 3, 8, 1, 9, 2]:
    heap.push(n)
print([heap.pop() for _ in range(6)])
