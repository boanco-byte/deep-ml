import numpy as np

def pegasos_kernel_svm(data: np.ndarray, labels: np.ndarray, kernel='linear', lambda_val=0.01, iterations=100, sigma=1.0) -> tuple:
    """
    Train a kernel SVM using the deterministic Pegasos algorithm.
    
    Args:
        data: Training data of shape (n_samples, n_features)
        labels: Labels of shape (n_samples,) with values in {-1, 1}
        kernel: 'linear' or 'rbf'
        lambda_val: Regularization parameter
        iterations: Number of training iterations
        sigma: RBF kernel bandwidth (only used if kernel='rbf')
    
    Returns:
        Tuple of (alphas, bias) where alphas is a list and bias is a float
    """
    if kernel == 'linear':
        K = data @ data.T
    else:
        sq_norm = np.sum(data ** 2, axis=1, keepdims = True)
        dist_sq = np.maximum(sq_norm + sq_norm.T - 2 * (data @ data.T), 0.0)
        K = np.exp(-dist_sq / (2 * sigma ** 2))
    
    n_samples, dim = np.shape(data)

    alphas = np.zeros(n_samples)
    bias = 0.0

    for t in range(1, iterations + 1):
        learning_rate = 1 / (lambda_val * t)

        for i in range(n_samples):
            decision_val = np.sum(alphas * labels * K[i, :]) + bias

            if decision_val * labels[i] < 1:
                alphas[i] = (1 - learning_rate * lambda_val) * alphas[i] + learning_rate
                bias += learning_rate * labels[i]

            else:
                alphas[i] = (1 - learning_rate * lambda_val) * alphas[i]
        
    return alphas, bias