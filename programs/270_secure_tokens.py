import secrets

print("URL-safe:", secrets.token_urlsafe(16))
print("Hex:", secrets.token_hex(8))
print("PIN:", "".join(secrets.choice("0123456789") for _ in range(6)))
