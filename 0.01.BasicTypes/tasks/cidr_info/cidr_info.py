def cidr_info(cidr: str) -> tuple[int, int, int]:
    ip, prefix = cidr.split("/")
    octets = list(map(int, ip.split(".")))
    ip_int = (octets[0] << 24) | (octets[1] << 16) | (octets[2] << 8) | octets[3]

    mask = ~((1 << (int(prefix) - 32)) - 1)

    network_address = ip_int & mask
    broadcast_address = ip_int | ~mask
    address_count = 2**(int(prefix) - 32)

    return (
        network_address,
        broadcast_address,
        address_count,
    )
