text = "Hi!"
bits = " ".join(f"{b:08b}" for b in text.encode())
print(bits)
print(bytes(int(chunk, 2) for chunk in bits.split()).decode())
