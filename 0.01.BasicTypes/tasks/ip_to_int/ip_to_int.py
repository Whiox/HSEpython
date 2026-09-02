def ip_to_int(address: str) -> int:
    octets = list(map(int, address.split(".")))
    a, b, c, d = octets
    return (a << 24) | (b << 16) | (c << 8) | d
