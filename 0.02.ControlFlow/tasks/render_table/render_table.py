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

    first_head = head[0]
    middle_head = head[1:-1]
    last_head = head[-1]

    head_row = f"{first_head:{alignments[0]}{max_lens[0]}}"
    underhead_row = "-" * max_lens[0]

    for col_index, item in enumerate(middle_head):
        if col_index == 1:
            head_row += " "
        head_row += f"| {item:{alignments[col_index + 1]}{max_lens[col_index + 1] + 1}}"
        underhead_row += "-+-" + "-" * max_lens[col_index + 1]

    if len(head) > 1:
        if not middle_head:
            head_row += " "
        head_row += f"| {last_head:{alignments[-1]}{max_lens[-1]}}"
        underhead_row += "-+-" + "-" * max_lens[-1]

    table.append(head_row)
    table.append(underhead_row)

    for row in body:
        new_row = ""

        for col_index, col in enumerate(row):
            space_shift = 1
            if col_index == colls_count - 1:
                space_shift = 0
            new_row += f"{col:{alignments[col_index]}{max_lens[col_index] + space_shift}}| "

        new_row = new_row[:-2].rstrip()
        table.append(new_row)

    return table
