import base64

message = "Hello, CarryAura!"
encoded = base64.b64encode(message.encode()).decode()
print(encoded)
print(base64.b64decode(encoded).decode())
print(base64.urlsafe_b64encode(b"\xfb\xff\xfe").decode())
