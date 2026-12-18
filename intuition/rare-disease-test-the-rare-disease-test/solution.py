def chance_sick(base_rate, catch_rate, false_alarm_rate):
    # base_rate: share of people who have the disease
    # catch_rate: chance a sick person tests positive
    # false_alarm_rate: chance a healthy person tests positive
    # someone tested positive: return the chance they are sick
    true_positives = base_rate * catch_rate
    false_positives = (1 - base_rate) * false_alarm_rate
    return true_positives / (true_positives + false_positives)
