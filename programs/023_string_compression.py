def compress(text):
    if not text:
        return ""
    out, count = [], 1
    for prev, cur in zip(text, text[1:]):
        if cur == prev:
            count += 1
        else:
            out.append(f"{prev}{count}")
            count = 1
    out.append(f"{text[-1]}{count}")
    return "".join(out)

print(compress(input("Enter text (e.g. aaabbc): ")))
