import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method

    if not a or not a[0]:
        return []

    rows = len(a)
    cols = len(a[0])

    if rows * cols != new_shape[0] * new_shape[1]:
        return []

    reshaped_matrix = []
    tmp = []

    for i in range(rows):
        for j in range(cols):
            tmp.append(a[i][j])

            if len(tmp) == new_shape[1]:
                reshaped_matrix.append(tmp)
                tmp = []

    return reshaped_matrix