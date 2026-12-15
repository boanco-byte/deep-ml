import math

def wasted(true_chances, planned_chances):
    # true_chances: how often each outcome really happens
    # planned_chances: the chances you set your questions up for
    # return the extra yes/no questions per outcome, on average
    num = len(true_chances)
    cross_entropy = 0.0
    true_entropy = 0.0

    for p, q in zip(true_chances, planned_chances):
        true_entropy -= p * math.log2(p) if p > 0 else 0.0
        cross_entropy -= p * math.log2(q) if q > 0 and p > 0 else 0.0
            
    return cross_entropy - true_entropy