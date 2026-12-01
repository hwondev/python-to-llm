import numpy as np
from fit import fit_line

rng = np.random.default_rng(4)
t = np.linspace(0, 10, 100)                      # 점 100개
y = 3 + 2 * t + rng.normal(0, 1, 100)            # 참값 절편 3 · 기울기 2 + 잡음
A = np.column_stack([np.ones_like(t), t])
print("fit_line        ", fit_line(t, y).round(4))
print("np.polyfit      ", np.polyfit(t, y, 1)[::-1].round(4))
print("np.linalg.lstsq ", np.linalg.lstsq(A, y)[0].round(4))
