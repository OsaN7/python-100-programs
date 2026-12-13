class Subject:
    def __init__(self):
        self._observers = []

    def subscribe(self, observer):
        self._observers.append(observer)

    def notify(self, value):
        for observer in self._observers:
            observer(value)

temperature = Subject()
temperature.subscribe(lambda t: print("Display:", t))
temperature.subscribe(lambda t: print("ALERT: too hot!") if t > 30 else None)
for reading in (22, 35):
    temperature.notify(reading)
