import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    xtx = np.transpose(X) @ X

    if np.linalg.det(xtx) == 0:
        return []

    theta = np.linalg.inv(xtx) @ np.transpose(X) @ y

    return np.round(theta, 4)