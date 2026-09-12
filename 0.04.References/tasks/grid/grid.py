Matrix = list[list[int]]


def make(rows: int, cols: int, fill: int = 0) -> Matrix:
    return [[fill] * cols for _ in range(rows)]


def is_rectangular(matrix: Matrix) -> bool:
    if not matrix:
        return False

    rows: int = 0

    for row in matrix:
        curr_rows: int = 0

        for value in row:
            curr_rows += 1

            if not value:
                return False

        if rows == 0:
            rows = curr_rows
        elif rows != curr_rows:
            return False

    return bool(len(matrix) == rows)


def set_cell(matrix: Matrix, row: int, col: int, value: int) -> None:
    matrix[col][row] = value
    return


def row_sums(matrix: Matrix) -> list[int]:
    return [sum(row) for row in matrix]


def column_sums(matrix: Matrix) -> list[int]:
    if len(matrix) == 0:
        return []
    if len(matrix[0]) == 0:
        return []

    sums: list[int] = [0 for _ in range(len(matrix[0]))]

    for row in matrix:
        for index, value in enumerate(row):
            sums[index] += value

    return sums


def transpose(matrix: Matrix) -> Matrix:
    if len(matrix) == 0:
        return []
    if len(matrix[0]) == 0:
        return []

    transposed: Matrix = [[0] * len(matrix) for _ in range(len(matrix[0]))]

    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            transposed[j][i] = matrix[i][j]

    return transposed
