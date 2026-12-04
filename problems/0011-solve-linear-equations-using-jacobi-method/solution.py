import numpy as np
def solve_jacobi(A: np.ndarray, b: np.ndarray, n: int) -> list:
    rows, cols = A.shape

    x = np.zeros(cols)

    col_sums = np.sum(A, axis = 0)

    for _ in range(n):
        x_new = np.zeros(cols)
        for i in range(rows):
            row_sum = np.dot(A[i, :], x) - A[i, i] * x[i]
            x_new[i] = (b[i] - row_sum) / A[i, i]
        x = x_new

    return x