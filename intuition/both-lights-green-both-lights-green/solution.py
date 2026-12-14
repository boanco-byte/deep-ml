def chance_both(log):
    # log: a list of days, each [first_green, second_green]: 1 if that light was green that day, 0 if not
    # return the chance that both lights are green on a day
    mask = [day == [1, 1] for day in log]

    return sum(mask) / len(log)
