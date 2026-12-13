def generate(n):
    out = []

    def build(current, opened, closed):
        if len(current) == 2 * n:
            out.append(current)
            return
        if opened < n:
            build(current + "(", opened + 1, closed)
        if closed < opened:
            build(current + ")", opened, closed + 1)

    build("", 0, 0)
    return out

print(generate(3))
