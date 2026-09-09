def common_elements(a: list[int], b: list[int]) -> list[int]:
    return sorted(list(set(a) & set(b)))
