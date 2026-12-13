import hashlib
import hmac
import os

def hash_password(password, salt=None):
    salt = salt or os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100_000)
    return salt, digest

def verify(password, salt, digest):
    return hmac.compare_digest(hash_password(password, salt)[1], digest)

salt, digest = hash_password("s3cret")
print(verify("s3cret", salt, digest), verify("wrong", salt, digest))
