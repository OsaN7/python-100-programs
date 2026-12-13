class Dog:
    def speak(self):
        return "Woof"

class Cat:
    def speak(self):
        return "Meow"

REGISTRY = {"dog": Dog, "cat": Cat}

def make_animal(kind):
    try:
        return REGISTRY[kind]()
    except KeyError:
        raise ValueError(f"unknown animal: {kind}") from None

for kind in ("dog", "cat"):
    print(kind, make_animal(kind).speak())
