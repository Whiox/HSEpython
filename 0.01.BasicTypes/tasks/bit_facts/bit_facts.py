def bit_facts(n: int, k: int) -> tuple[bool, int, int]:
    return ((n & 1) == 0, n << k, bin(n).count("1"))
