def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    means = []

    if mode == "column":
        matrix = list(zip(*matrix))

    length = len(matrix)
    quantity = len(matrix[0])

    for i in range(length):
        sum = 0

        for j in range(quantity):
            sum += matrix[i][j]
        
        means.append(sum / quantity)

    return means