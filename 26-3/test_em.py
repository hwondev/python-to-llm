import numpy as np

from em import e_step, em, loglik, m_step
from stay import x

W, M, S = np.array([0.5, 0.5]), np.array([20.0, 30]), np.array([10.0, 10])


def test_rows_sum_to_one():                      # 점마다 책임을 다 더하면 1
    assert np.allclose(e_step(x, W, M, S).sum(axis=1), 1)


def test_loglik_never_drops():                   # 한 바퀴마다 가능도는 줄지 않아요
    w, m, s = W, M, S
    old = loglik(x, w, m, s)
    for _ in range(20):
        w, m, s = m_step(x, e_step(x, w, m, s))
        new = loglik(x, w, m, s)
        assert new >= old - 1e-9
        old = new


def test_tiny_s_is_kmeans():                     # s가 아주 작으면 가까운 중심이 몽땅
    pts, C = np.array([18.0, 25, 30]), np.array([11.1, 42.7])
    r = e_step(pts, W, C, np.array([1.0, 1]))
    assert r.round(6).tolist() == [[1, 0], [1, 0], [0, 1]]


def test_fit_finds_two_kinds():                  # 엉성한 시작 → 평균 9.8 · 40.3
    w, m, s = em(x, [20, 30], [10, 10])
    assert m.round(1).tolist() == [9.8, 40.3]
