import re
from itertools import groupby

def encode(text):
    return "".join(f"{len(list(group))}{ch}" for ch, group in groupby(text))

def decode(text):
    return "".join(ch * int(n) for n, ch in re.findall(r"(\d+)(\D)", text))

packed = encode("WWWWBBBWW")
print(packed)
print(decode(packed))
