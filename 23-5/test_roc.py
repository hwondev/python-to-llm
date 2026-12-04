import numpy as np

from roc import auc, pair_auc, roc_points


def test_perfect():                              # 바쁜 날 확률이 모두 더 높으면 넓이 1
    p = np.array([0.9, 0.8, 0.3, 0.1])
    y = np.array([1.0, 1, 0, 0])
    assert auc(roc_points(p, y)) == 1 and pair_auc(p, y) == 1


def test_all_same():                             # 확률이 모두 같으면 대각선 · 넓이 0.5
    p = np.full(4, 0.2)
    y = np.array([1.0, 0, 1, 0])
    assert np.allclose(roc_points(p, y), [[0, 0], [1, 1]]) and auc(roc_points(p, y)) == 0.5


def test_area_equals_pairs():                    # 넓이 = 쌍으로 견준 값
    rng = np.random.default_rng(0)
    p = rng.random(30).round(1)                  # 같은 값이 섞이게 소수 한 자리
    y = (rng.random(30) < 0.4).astype(float)
    assert np.isclose(auc(roc_points(p, y)), pair_auc(p, y))
