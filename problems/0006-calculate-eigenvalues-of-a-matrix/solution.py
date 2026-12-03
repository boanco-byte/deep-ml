def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    if not matrix or not matrix[0]:
        return []

    det = matrix[0][0] * matrix[1][1] - matrix[1][0] * matrix[0][1]
    trace = 0

    rows = len(matrix)
    for i in range(rows):
        trace += matrix[i][i]

    delta = trace ** 2 - 4 * det
    sqrt_delta = delta ** 0.5

    lambda_1 = (trace + sqrt_delta) / 2
    lambda_2 = (trace - sqrt_delta) / 2    

    return sorted([lambda_1, lambda_2], reverse = True)