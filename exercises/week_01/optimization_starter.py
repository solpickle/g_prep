"""Scalar squared-error optimization exercise for GP-W01-D02."""


def fit_weight(
    x: float,
    y: float,
    initial_weight: float,
    learning_rate: float,
    steps: int,
) -> float:
    """Return the weight after `steps` updates.

    Model: prediction = weight * x
    Loss: 0.5 * (weight * x - y) ** 2

    Assume x, y, initial_weight, and learning_rate are finite, learning_rate
    is positive, and steps is a nonnegative integer.
    """
    weight = initial_weight
    gradient = x * (x * weight - y)

    for _ in range(steps):
        weight -= learning_rate * gradient

    return weight
