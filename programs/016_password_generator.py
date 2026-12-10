import secrets
import string

length = int(input("Password length: "))
alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
print("".join(secrets.choice(alphabet) for _ in range(length)))
