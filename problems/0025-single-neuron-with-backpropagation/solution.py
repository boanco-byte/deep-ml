import numpy as np

def forward_pass(features: np.ndarray, weights: np.ndarray, bias: float)  -> (np.ndarray):
    z = features @ weights + bias
    probabilities = 1 / (1 + np.exp(-z))

    return probabilities

def loss_calculation(probabilities: np.ndarray, labels: np.ndarray) -> (np.ndarray, float):
    err = probabilities - labels
    sum_squared_err = np.sum(err ** 2)

    return err, sum_squared_err / np.shape(probabilities)[0]

def backward_pass(probabilities: np.ndarray, error: np.ndarray, features: np.ndarray) -> (np.ndarray, float):
    n = features.shape[0]
    dz = error * probabilities * (1 - probabilities)

    grad_w = (2 / n) * (features.T @ dz)
    grad_b = (2 / n) * np.sum(dz)

    return grad_w, float(grad_b)

def parameter_update(weights: np.ndarray, bias: np.ndarray, grad_wj: np.ndarray, grad_b: np.ndarray, learning_rate: float) -> (np.ndarray, float):
    weights -= learning_rate * grad_wj
    bias -= learning_rate * grad_b

    return weights, bias

def train_neuron(features: np.ndarray, labels: np.ndarray, initial_weights: np.ndarray, initial_bias: float, learning_rate: float, epochs: int) -> (np.ndarray, float, list[float]):
    weights = initial_weights
    bias = initial_bias

    mse_values = []

    for _ in range(epochs):
        probabilities = forward_pass(features, weights, bias)
        error, mse = loss_calculation(probabilities, labels)
        mse_values.append(mse)

        grad_w, grad_b = backward_pass(probabilities, error, features)
        weights, bias = parameter_update(weights, bias, grad_w, grad_b, learning_rate)

    updated_weights = np.round(weights, 4)
    updated_bias = round(bias, 4)
    mse_values = [round(val, 4) for val in mse_values]

    return updated_weights, updated_bias, mse_values