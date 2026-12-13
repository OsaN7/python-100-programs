class CircularBuffer:
    def __init__(self, size):
        self.size = size
        self.data = [None] * size
        self.start = 0
        self.count = 0

    def append(self, item):
        end = (self.start + self.count) % self.size
        self.data[end] = item
        if self.count == self.size:
            self.start = (self.start + 1) % self.size
        else:
            self.count += 1

    def to_list(self):
        return [self.data[(self.start + i) % self.size] for i in range(self.count)]

buffer = CircularBuffer(3)
for n in range(1, 6):
    buffer.append(n)
print(buffer.to_list())
