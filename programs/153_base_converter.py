DIGITS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def to_base(n, base):
    if n == 0:
        return "0"
    sign, n = ("-" if n < 0 else ""), abs(n)
    out = []
    while n:
        n, remainder = divmod(n, base)
        out.append(DIGITS[remainder])
    return sign + "".join(reversed(out))

def from_base(text, base):
    return int(text, base)

for base in (2, 8, 16, 36):
    encoded = to_base(255, base)
    print(f"255 in base {base}: {encoded} (back: {from_base(encoded, base)})")
