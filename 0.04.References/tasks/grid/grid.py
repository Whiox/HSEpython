Matrix = list[list[int]]


def make(rows: int, cols: int, fill: int = 0) -> Matrix:
    return [[fill] * cols for _ in range(rows)]


def is_rectangular(matrix: Matrix) -> bool:
    if not matrix or not matrix[0]:
        return False

    cols = len(matrix[0])
    return all(len(row) == cols for row in matrix)


def set_cell(matrix: Matrix, row: int, col: int, value: int) -> None:
    matrix[row][col] = value
    return


def row_sums(matrix: Matrix) -> list[int]:
    return [sum(row) for row in matrix]


def column_sums(matrix: Matrix) -> list[int]:
    if not len(matrix) or not len(matrix[0]):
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
