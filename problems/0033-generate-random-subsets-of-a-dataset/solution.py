import numpy as np

def get_random_subsets(X, y, n_subsets, replacements=True):
    n_samples = X.shape[0]
    subsample_size = n_samples if replacements else (n_samples // 2)
    
    subsets = []
    for _ in range(n_subsets):
        idx = np.random.choice(n_samples, size=subsample_size, replace=replacements)
        
        subsets.append((X[idx], y[idx]))
        
    return subsets