def seconds_to_time(total: int) -> tuple[int, int, int]:
    return (total // 3600, (total // 60) % 60, total % 60)
