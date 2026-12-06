"""Deliberately flawed starter for GP-W01-D01. Do not use as a reference."""


def binary_search_first(values: list[int], target: int) -> int:
    """Return the first index of target in sorted values, or -1 if absent."""
    left = 0
    right = len(values) - 1

    while left < right:
        mid = (left + right) // 2
        if values[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    if values[left] == target:
        return left
    return -1
