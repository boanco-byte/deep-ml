def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.

    if not a or not a[0] or not b:
        return -1

    a_rows = len(a)
    a_cols = len(a[0])

    if a_cols != len(b):
        return -1

    result = []

    for i in range(a_rows):
        total = 0
        for j in range(a_cols):
            total += a[i][j] * b[j]
        result.append(total)

    return result