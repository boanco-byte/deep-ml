
import numpy as np

def rmse(y_true, y_pred):
    y_true = np.asarray(y_true)
    y_pred = np.asarray(y_pred)

    if y_true.shape != y_pred.shape:
        raise ValueError
    if y_true.size == 0:
        raise ValueError

    rmse_res = np.mean((y_true - y_pred) ** 2)
    return round(float(np.sqrt(rmse_res)), 3)
