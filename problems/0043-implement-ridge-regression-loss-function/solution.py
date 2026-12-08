import numpy as np

def ridge_loss(X: np.ndarray, w: np.ndarray, y_true: np.ndarray, alpha: float) -> float:
    n_samples = X.shape[0]

    y_pred = X @ w
    residuals = y_true - y_pred

    mse_loss = np.mean(residuals ** 2)
    l2_penalty = alpha * np.sum(w ** 2)

    total_loss = mse_loss + l2_penalty

    return float(total_loss)
