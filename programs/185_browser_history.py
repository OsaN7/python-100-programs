from collections import deque

class BrowserHistory:
    def __init__(self, limit=5):
        self.back = deque(maxlen=limit)
        self.forward = []
        self.current = "home"

    def visit(self, url):
        self.back.append(self.current)
        self.current = url
        self.forward.clear()

    def go_back(self):
        if self.back:
            self.forward.append(self.current)
            self.current = self.back.pop()
        return self.current

    def go_forward(self):
        if self.forward:
            self.back.append(self.current)
            self.current = self.forward.pop()
        return self.current

h = BrowserHistory()
for page in ("news", "mail", "maps"):
    h.visit(page)
print(h.go_back(), h.go_back(), h.go_forward())
