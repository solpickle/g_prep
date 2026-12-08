"""Masked-softmax starter for GP-W01-D03."""

from math import exp
from typing import Sequence


def masked_softmax(
    logits: Sequence[Sequence[float]],
    keep_mask: Sequence[Sequence[bool]],
) -> list[list[float]]:
    """Return a row-wise masked softmax with the same rectangular shape.

    True in `keep_mask` marks a valid position. False positions receive zero.
    A row with no valid positions maps to an all-zero row. Both inputs must be
    rectangular, have the same batch and row dimensions, and contain finite
    logits. Inputs are not modified.
    """
    if len(logits) != len(keep_mask):
        raise ValueError("batch dimensions must match")

    if logits:
        width = len(logits[0])
        if any(len(row) != width for row in logits):
            raise ValueError("logits must be rectangular")

    output: list[list[float]] = []
    for row, row_mask in zip(logits, keep_mask):
        if len(row) != len(row_mask):
            raise ValueError("logit and mask row dimensions must match")

        if not row:
            output.append([])
            continue

        row_max = max(row)
        numerators = [
            exp(value - row_max) if keep else 0.0
            for value, keep in zip(row, row_mask)
        ]
        denominator = sum(numerators)
        if denominator == 0.0:
            output.append([0.0] * len(row))
        else:
            output.append([value / denominator for value in numerators])

    return output
