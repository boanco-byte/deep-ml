def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    N = len(vectors)
    size = len(vectors[0])
    denom = size - 1

    centered = []
    for i in range(N):
        avg = sum(vectors[i]) / size
        row = []
        for j in range(size):
            row.append(vectors[i][j] - avg)
        centered.append(row)

    cov = []
    for i in range(N):
        row = []
        for j in range(N):
            row.append(0.0)
        cov.append(row)

    for i in range(N):
        for j in range(i, N):
            total = 0.0
            for k in range(size):
                total += centered[i][k] * centered[j][k]
            val = total / (denom)

            cov[i][j] = cov[j][i] = val 

    return cov