def line_stats(line: str) -> tuple[int, int, int, int, float]:
    numbers = tuple(map(int, line.split()))

    return (
        len(numbers), 
        sum(numbers), 
        min(numbers), 
        max(numbers), 
        round(sum(numbers) / len(numbers), 2)
    )
