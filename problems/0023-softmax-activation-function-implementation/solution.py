import math

def softmax(scores: list[float]) -> list[float]:
    max_value = max(scores)

    exp_scores  = [math.exp(x - max_value) for x in scores]
    total_exp = sum(exp_scores)

    result = [x / total_exp for x in exp_scores]

    return result