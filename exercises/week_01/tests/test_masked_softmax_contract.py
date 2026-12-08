"""Contract cases for GP-W01-D03."""

import pytest

from exercises.week_01.masked_softmax_starter import masked_softmax


def test_probability_contract_case_1() -> None:
    result = masked_softmax([[1000.0, 1001.0, 999.0]], [[True, False, True]])
    assert result[0] == pytest.approx([0.7310585786, 0.0, 0.2689414214])


def test_probability_contract_case_2() -> None:
    result = masked_softmax([[2.0, -1.0, 8.0]], [[False, True, False]])
    assert result == [[0.0, 1.0, 0.0]]


def test_probability_contract_case_3() -> None:
    result = masked_softmax([[1.0, 2.0], [3.0, 4.0]], [[False, False], [True, True]])
    assert result[0] == [0.0, 0.0]
    assert sum(result[1]) == pytest.approx(1.0)


def test_probability_contract_case_4() -> None:
    result = masked_softmax([[0.0, 1000.0]], [[True, False]])
    assert result == [[1.0, 0.0]]


def test_probability_contract_case_5() -> None:
    result = masked_softmax([[10000.0, 10001.0]], [[True, True]])
    assert result[0] == pytest.approx([0.2689414214, 0.7310585786])


def test_probability_contract_case_6() -> None:
    assert masked_softmax([], []) == []


def test_probability_contract_case_7() -> None:
    with pytest.raises(ValueError):
        masked_softmax([[1.0]], [])


def test_probability_contract_case_8() -> None:
    with pytest.raises(ValueError):
        masked_softmax([[1.0, 2.0], [3.0]], [[True, True], [True]])


def test_probability_contract_case_9() -> None:
    with pytest.raises(ValueError):
        masked_softmax([[1.0, 2.0]], [[True]])


def test_probability_contract_case_10() -> None:
    logits = [[2.0, -1.0]]
    keep_mask = [[True, False]]
    logits_before = [row.copy() for row in logits]
    mask_before = [row.copy() for row in keep_mask]

    masked_softmax(logits, keep_mask)

    assert logits == logits_before
    assert keep_mask == mask_before
