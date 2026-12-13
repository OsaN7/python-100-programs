import configparser

SAMPLE = """
[server]
host = 127.0.0.1
port = 8080
debug = true

[database]
name = shop
"""

config = configparser.ConfigParser()
config.read_string(SAMPLE)

print(config["server"]["host"])
print(config.getint("server", "port") + 1)
print(config.getboolean("server", "debug"))
print(config.get("database", "user", fallback="not set"))
