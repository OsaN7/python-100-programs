def xor(data, key):
    return bytes(b ^ key[i % len(key)] for i, b in enumerate(data))

cipher = xor(b"Meet at noon", b"key")
print(cipher.hex())
print(xor(cipher, b"key").decode())
