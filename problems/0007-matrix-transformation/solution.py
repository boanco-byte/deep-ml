import numpy as np

def transform_matrix(A: list[list[int|float]], T: list[list[int|float]], S: list[list[int|float]]) -> list[list[int|float]]:
    T_np = np.array(T)
    A_np = np.array(A)
    S_np = np.array(S)

    if not np.linalg.det(T) or not np.linalg.det(S):
        return -1

    return np.linalg.inv(T) @ A @ S
