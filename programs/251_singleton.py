class Config:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.settings = {}
        return cls._instance

a, b = Config(), Config()
a.settings["theme"] = "dark"
print(a is b, b.settings)
