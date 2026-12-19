import math

def chances(scores):
    # scores: one number per option, can be huge or very negative
    # return one chance per option, adding up to 1
    max_score = max(scores)
    shifted_scores = [s - max_score for s in scores]

    exp_scores = [math.exp(s) for s in shifted_scores]
    sum_exp = sum(exp_scores)

    return [e / sum_exp for e in exp_scores]
