"""Contract tests for the intentionally flawed Week 01 starter.

Some tests are expected to fail until the learner repairs the implementation.
"""

from exercises.week_01.buggy_binary_search import binary_search_first


def test_empty_input() -> None:
    assert binary_search_first([], 3) == -1


def test_single_matching_item() -> None:
    assert binary_search_first([4], 4) == 0


def test_single_nonmatching_item() -> None:
    assert binary_search_first([4], 3) == -1


def test_target_at_right_boundary() -> None:
    assert binary_search_first([1, 3, 5, 7], 7) == 3


def test_target_inside_range() -> None:
    assert binary_search_first([1, 2, 3, 4], 2) == 1


def test_returns_first_duplicate() -> None:
    assert binary_search_first([1, 2, 2, 2, 3, 4, 5], 2) == 1


def test_absent_target_between_values() -> None:
    assert binary_search_first([1, 3, 5, 7], 4) == -1
