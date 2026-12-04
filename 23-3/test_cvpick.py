import numpy as np

from cvpick import cv_table, one_se, poly


def test_one_se_picks_simple():                  # 2.5 + 0.3 = 2.8 안에 1차(2.7)가 들어요
    tab = {1: (2.7, 0.1), 2: (2.9, 0.2), 3: (2.5, 0.3)}
    assert one_se(tab) == (3, 1)


def test_one_se_keeps_best():                    # 단순한 후보가 모두 선 밖이면 가장 좋은 그대로
    tab = {1: (3.0, 0.1), 2: (2.9, 0.2), 3: (2.5, 0.3)}
    assert one_se(tab) == (3, 3)


def test_poly_keeps_degree():                    # 함수마다 자기 차수를 기억해요
    makers = {d: poly(d) for d in (1, 2, 3)}
    assert [make().scaler.degree for make in makers.values()] == [1, 2, 3]


def test_cv_table_exact_line():                  # 규칙이 직선이고 잡음이 없으면 오차 0
    x = np.arange(20.0)
    X = np.column_stack([x, x % 2])
    m, s = cv_table({1: poly(1)}, X, 3 * x + 2 * (x % 2) + 1)[1]
    assert m < 1e-9 and s < 1e-9
