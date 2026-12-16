def effect(paths):
    # paths: every route from the input to the output,
    #        each a list of its stages' rates, in order
    # return how much the output moves per 1 unit of nudge at the input
    total = 0.0

    for row in paths:
        prod = 1.0
        
        for x in row:
            prod *= x
        total += prod

    return total