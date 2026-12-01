import numpy as np
from fit import columns, fit_poly

rng = np.random.default_rng(7)                   # 13-4 curve.py와 같은 점 50개
t = np.linspace(-3, 3, 50)
y = 1 + 0.5 * t - 0.3 * t ** 2 + rng.normal(0, 0.2, 50)


def sse(t, y, c, deg):                           # 제곱의 합
    e = y - columns(t, deg) @ c
    return e @ e


def scores(t, y, degs):                          # 짝수 자리로 맞추고 홀수 자리로 재기
    out = []
    for deg in degs:
        c = fit_poly(t[::2], y[::2], deg)
        out.append((deg, sse(t[::2], y[::2], c, deg), sse(t[1::2], y[1::2], c, deg)))
    return out


if __name__ == "__main__":
    print("차수   맞춘 쪽   잰 쪽")
    for deg, fit_s, test_s in scores(t, y, range(1, 8)):
        print(f"{deg}     {fit_s:7.3f}  {test_s:7.3f}")
