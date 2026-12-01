import numpy as np
import pytest


def test_row_is_added_to_every_row():
    m = np.zeros((3, 4))
    row = np.array([1, 2, 3, 4])
    assert (m + row).tolist() == [[1, 2, 3, 4]] * 3   # 줄마다 같은 행을 더해요


def test_column_needs_shape_3_1():
    m = np.zeros((3, 4))
    col = np.array([10, 20, 30])
    with pytest.raises(ValueError):
        m + col                                  # (3, 4)와 (3,)은 안 맞아요
    assert (m + col[:, None])[:, 0].tolist() == [10, 20, 30]


def test_times_table():
    n = np.arange(1, 10)
    table = n[:, None] * n                       # (9, 1) × (9,) → (9, 9)
    assert table.shape == (9, 9)
    assert table[6, 7] == 56                     # 7 × 8


def test_broadcast_does_not_copy():
    row = np.arange(4)
    big = np.broadcast_to(row, (3, 4))
    assert big.strides == (0, 8)                 # 다음 줄로 가는 보폭이 0
    assert np.shares_memory(row, big)
