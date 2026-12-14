import math

def sentence_score(chances):
    # chances: the chance of each word in the sentence, in order
    # return one score: a likelier sentence scores higher
    score = 0.0
    
    for p in chances:
        score += math.log(p)
    return score
