def invert_dict(mapping: dict[str, int]) -> dict[int, str]:
    return {mapping[key]: key for key in mapping.keys()}
