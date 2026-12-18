import numpy as np

def chances(scores):
    # scores: one number per option, any size, can be negative
    # return one chance per option
    max_score = max(scores)
    shifted_scores = [s - max_score for s in scores]

    exp_scores = [np.exp(s) for s in shifted_scores]
    sum_exp = sum(exp_scores)

    return [e / sum_exp for e in exp_scores]
