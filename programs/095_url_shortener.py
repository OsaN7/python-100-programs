import random
import string

urls = {}

def shorten(url):
    code = "".join(random.choices(string.ascii_letters + string.digits, k=6))
    urls[code] = url
    return f"short.ly/{code}"

def expand(short):
    return urls.get(short.split("/")[-1], "Not found")

short = shorten("https://github.com")
print(short)
print(expand(short))
