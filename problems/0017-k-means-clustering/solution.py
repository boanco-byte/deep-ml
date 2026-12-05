def euclidean_distance(A: tuple[float, ...], B: tuple[float, ...]) -> float:
    return sum((a - b) ** 2 for a, b in zip(A, B)) ** 0.5

def k_means_clustering(points: list[tuple[float, ...]], k: int, initial_centroids: list[tuple[float, ...]], max_iterations: int) -> list[tuple[float, ...]]:
    num_points = len(points)
    dim = len(points[0])

    centroids = list(initial_centroids)

    for _ in range(max_iterations):
        count = [0.0] * k
        cluster_sums = [[0.0] * dim for _ in range(k)]

        for i in range(num_points):
            distance = [0] * k
            for j in range(k):
                distance[j] = euclidean_distance(points[i], centroids[j])

            min_idx = min(range(len(distance)), key = distance.__getitem__)
            count[min_idx] += 1

            for d in range(dim):
                cluster_sums[min_idx][d] += points[i][d]

        for i in range(k):
            if count[i] > 0:
                centroids[i] = tuple(cluster_sums[i][d] / count[i] for d in range(dim))

    final_centroids = [tuple(round(coord, 4) for coord in centroid) for centroid in centroids]
    
    return final_centroids