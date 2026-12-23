
import numpy as np

def r_squared(y_true, y_pred):
    mean_y_true = np.mean(y_true)

    ssr = np.sum((y_pred - y_true) ** 2)
    sst = np.sum((y_pred - mean_y_true) ** 2)

    return 1 - ssr / sst if sst != 0 else 0.0