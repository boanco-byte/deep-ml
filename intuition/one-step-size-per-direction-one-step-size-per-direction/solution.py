def steps(slopes_seen, step_size):
    # slopes_seen: one list per direction, every slope felt so far
    # step_size: the biggest step you'd ever take
    # return the step to take now in each direction
  next_steps = []

  for slopes in slopes_seen:
    n = len(slopes)

    avg_slope = sum(slopes) / n

    rms_slope = (sum(s**2 for s in slopes) / n) ** 0.5

    step_ratio = avg_slope / (rms_slope)
    step = -step_size * step_ratio

    next_steps.append(step)

  return next_steps