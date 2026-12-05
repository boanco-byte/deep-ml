import math

def sigmoid(z):
    return 1 / (1 + math.exp(-z))

def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):
    rows = len(features)
    cols = len(features[0])
    
    z = [0.0] * rows
    for i in range(rows):
        for j in range(cols):
            z[i] += features[i][j] * weights[j]
        z[i] += bias

    probabilities = [round(sigmoid(x), 4) for x in z]

    sum_err = sum((probabilities[i] - labels[i]) ** 2 for i in range(rows))
    mse = round(sum_err / rows, 4) 

    return probabilities, mse