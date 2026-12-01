import numpy as np
from fit import columns, fit_poly

rng = np.random.default_rng(7)
t = np.linspace(-3, 3, 50)
y = 1 + 0.5 * t - 0.3 * t ** 2 + rng.normal(0, 0.2, 50)   # 참값은 포물선
for deg in (1, 2, 3):
    c = fit_poly(t, y, deg)
    e = y - columns(t, deg) @ c
    print(f"{deg}차   계수 {c.round(3)}   제곱의 합 {e @ e:.3f}")
