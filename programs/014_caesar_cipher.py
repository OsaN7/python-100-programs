def shift_text(text, shift):
    out = []
    for c in text:
        if c.isalpha():
            base = ord("A") if c.isupper() else ord("a")
            out.append(chr((ord(c) - base + shift) % 26 + base))
        else:
            out.append(c)
    return "".join(out)

message = input("Message: ")
shift = int(input("Shift: "))
encrypted = shift_text(message, shift)
print("Encrypted:", encrypted)
print("Decrypted:", shift_text(encrypted, -shift))
