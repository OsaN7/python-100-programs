def power_mod(base, exp, mod):
    result = 1
    base %= mod
    while exp > 0:
        if exp & 1:
            result = result * base % mod
        base = base * base % mod
        exp >>= 1
    return result

print(power_mod(7, 128, 13), pow(7, 128, 13))
print(power_mod(2, 10**9, 1_000_000_007))
