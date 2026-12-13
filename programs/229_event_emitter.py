from collections import defaultdict

class EventEmitter:
    def __init__(self):
        self.handlers = defaultdict(list)

    def on(self, event, handler):
        self.handlers[event].append(handler)

    def off(self, event, handler):
        if handler in self.handlers[event]:
            self.handlers[event].remove(handler)

    def emit(self, event, *args):
        for handler in list(self.handlers[event]):
            handler(*args)

emitter = EventEmitter()

def greet(name):
    print("Hello,", name)

emitter.on("login", greet)
emitter.on("login", lambda name: print(name, "logged in"))
emitter.emit("login", "Asha")
emitter.off("login", greet)
emitter.emit("login", "Bikash")
