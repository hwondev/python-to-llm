import numpy as np

from em import e_step, em, loglik
from stay import x


def test_three_groups():                         # 무리 셋 → 로그 가능도 −117.32
    assert round(loglik(x, *em(x, [10, 30, 50], [10, 10, 10])), 2) == -117.32


def test_new_customers():                        # 16분 → 잠깐 0.79 · 21분 → 앉음 0.98
    r = e_step(np.array([16.0, 21.0]), *em(x, [20, 30], [10, 10]))
    assert r.round(2).tolist() == [[0.79, 0.21], [0.02, 0.98]]
