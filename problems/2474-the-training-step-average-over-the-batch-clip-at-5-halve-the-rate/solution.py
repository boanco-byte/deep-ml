import numpy as np

def learning_rate(step, steps_per_epoch, base_lr=0.7):
    """0.7 for the first 5 epochs, then halved at epoch 5 and at every half epoch after it."""
    e = step / steps_per_epoch

    if e < 5:
        return base_lr

    k = int((e - 5) / 0.5 + 1)

    return base_lr * (0.5 ** k)

def clip_and_update(params, grad_sums, lr, batch_size=128, max_norm=5.0):
    """Plain SGD on the batch-averaged gradient after clipping its global norm."""
    grads = [gs / batch_size for gs in grad_sums]
    s = float(sum(np.sum(g ** 2) for g in grads) ** 0.5) 

    if s > max_norm:
        c = max_norm / s
        grads = [g * c for g in grads]

    return [p - lr * g for p, g in zip(params, grads)], s

def train_step(params, grad_sums, step, steps_per_epoch, batch_size=128):
    """One step of the recipe: returns (new_params, lr, norm before clipping)."""
    lr = learning_rate(step, steps_per_epoch)
    new_params, s = clip_and_update(params, grad_sums, lr, batch_size)

    return new_params, lr, s
