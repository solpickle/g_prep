"""Contract cases for the GP-W01-D02 scalar optimizer exercise."""

import pytest

from exercises.week_01.optimization_starter import fit_weight


def test_zero_updates() -> None:
    assert fit_weight(2.0, 3.0, 0.0, 0.1, 0) == pytest.approx(0.0)


def test_stationary_weight() -> None:
    assert fit_weight(2.0, 3.0, 1.5, 0.1, 4) == pytest.approx(1.5)


def test_single_update() -> None:
    assert fit_weight(2.0, 3.0, 0.0, 0.1, 1) == pytest.approx(0.6)


def test_two_updates() -> None:
    assert fit_weight(2.0, 3.0, 0.0, 0.1, 2) == pytest.approx(0.96)


def test_loss_after_updates() -> None:
    final_weight = fit_weight(2.0, 3.0, 0.0, 0.1, 5)
    initial_loss = 0.5 * (0.0 * 2.0 - 3.0) ** 2
    final_loss = 0.5 * (final_weight * 2.0 - 3.0) ** 2
    assert final_loss < initial_loss
