import numpy as np
import pytest
from rows import normalize_rows


def test_rows_sum_to_one():
    X = np.array([[1, 1, 2], [3, 0, 1]])
    P = normalize_rows(X)
    assert P.shape == X.shape                    # 모양은 그대로
    assert np.allclose(P.sum(axis=1), 1.0)       # 줄마다 합이 1.0


def test_without_keepdims_fails():
    X = np.array([[1, 1, 2], [3, 0, 1]])
    with pytest.raises(ValueError):
        X / X.sum(axis=1)                        # (2, 3) ÷ (2,) — 끝자리 3과 2가 안 맞아요
