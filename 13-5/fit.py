import numpy as np


def fit_line(t, y):                              # y ≈ C + D t 에 가장 가까운 C, D
    t, y = np.asarray(t, float), np.asarray(y, float)
    A = np.column_stack([np.ones_like(t), t])    # 열 0 = 모두 1(절편) · 열 1 = t(기울기)
    return np.linalg.solve(A.T @ A, A.T @ y)     # 정규방정식 (13-3)


def columns(t, deg):                             # 열 = 1, t, t², … deg제곱까지
    return np.column_stack([t ** k for k in range(deg + 1)])


def fit_poly(t, y, deg):                         # 곡선도 열만 늘리면 돼요
    A = columns(np.asarray(t, float), deg)
    return np.linalg.solve(A.T @ A, A.T @ np.asarray(y, float))
