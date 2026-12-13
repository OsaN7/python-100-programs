def is_ipv4(text):
    parts = text.split(".")
    return len(parts) == 4 and all(
        p.isdigit() and str(int(p)) == p and 0 <= int(p) <= 255 for p in parts
    )

for address in ["192.168.1.1", "256.1.1.1", "1.2.3", "01.2.3.4", "0.0.0.0"]:
    print(f"{address:15} {is_ipv4(address)}")
