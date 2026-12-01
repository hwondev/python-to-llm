import numpy as np
from fit import fit_line

t = np.array([1, 2, 3])
y = np.array([1, 2, 2])                          # 점 세 개 — 한 직선 위에 있지 않아요
C, D = fit_line(t, y)
print(f"C = {C:.4f}   D = {D:.4f}")
e = y - (C + D * t)                              # 점마다 남은 차이
print("e =", e.round(4), "  제곱의 합", round(e @ e, 4))
for C2, D2 in ((0, 0.75), (1, 0.5), (0.5, 0.5)):  # 다른 직선들
    e2 = y - (C2 + D2 * t)
    print(f"C = {C2}, D = {D2}   제곱의 합 {e2 @ e2:.4f}")
