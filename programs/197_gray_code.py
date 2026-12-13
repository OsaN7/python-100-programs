def gray_code(bits):
    return [i ^ (i >> 1) for i in range(2 ** bits)]

for code in gray_code(3):
    print(f"{code:03b}")
