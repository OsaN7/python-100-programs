import hashlib

for name in ("md5", "sha1", "sha256"):
    print(f"{name:7}", hashlib.new(name, b"hello world").hexdigest())
