import numpy as np

def shuffle_data(X, y, seed=None):
    np.random.seed(seed)

    n = X.shape[0]
    perm = np.random.permutation(n)

    result = (X[perm], y[perm])

    return result