def render_table(rows: list[list[str]], alignments: str) -> list[str]:
    table: list[str] = []

    if not rows:
        return table

    colls_count = len(alignments)
    max_lens: list[int] = [0 for _ in range(colls_count)]

    for row in rows:
        for col_index, item in enumerate(row):
            max_lens[col_index] = max(max_lens[col_index], len(item))

    head: list[str] = rows[0]
    body: list[list[str]] = rows[1:]

    formated_head = [
        f"{cell:{alignments[index]}{max_lens[index]}}" for index, cell in enumerate(head)
    ]

    table.append(" | ".join(formated_head).rstrip())

    formated_underhead = ["-" * max_lens[index] for index in range(colls_count)]

    table.append("-+-".join(formated_underhead))

    for row in body:
        new_row: list[str] = []
        for col_index, col in enumerate(row):
            new_row.append(f"{col:{alignments[col_index]}{max_lens[col_index]}}")
        table.append(" | ".join(new_row).rstrip())

    print(table)

    return table
