import numpy as np

def gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size=1, method='batch'):
    """
    Perform gradient descent optimization.
    
    Args:
        X: Feature matrix of shape (m, n)
        y: Target values of shape (m,)
        weights: Initial weights of shape (n,)
        learning_rate: Step size for gradient descent
        n_epochs: Number of complete passes through the dataset
        batch_size: Size of batches for mini-batch gradient descent (default: 1)
        method: Type of gradient descent ('batch', 'stochastic', or 'mini_batch')
    
    Returns:
        Optimized weights
    """
    n_samples, n_features = X.shape

    if method == 'batch':
        batch_size = n_samples
    elif method == 'stochastic':
        batch_size = 1
    elif method == 'mini_batch':
        batch_size = batch_size

    batches = []
    for i in range(0, n_samples, batch_size):
        X_b = X[i : i + batch_size]
        y_b = y[i : i + batch_size]

        batches.append((X_b, y_b))

    for _ in range(n_epochs):
        for X_batch, y_batch in batches:
            y_pred = X_batch @ weights
            error = y_pred - y_batch

            grad_w = (2 / len(X_batch)) * X_batch.T @ error

            weights -= learning_rate * grad_w
    
    return weights