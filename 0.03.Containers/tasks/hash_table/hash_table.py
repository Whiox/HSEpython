def hash_table(pairs: list[tuple[int, str]], size: int) -> list[list[tuple[int, str]]]:
    table: list[list[tuple[int, str]]] = [[] for _ in range(size)]

    for number, word in pairs:
        bucket = table[number % size]
        for index, value in enumerate(bucket):
            if value[0] == number:
                table[number % size][index] = (number, word)
                break
        else:
            table[number % size].append((number, word))

    return table
