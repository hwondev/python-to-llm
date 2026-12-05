import numpy as np


def f(x, y):                                     # 원점에서 거리의 제곱
    return x ** 2 + y ** 2


if __name__ == "__main__":
    for t in (0.0, 1.0, 1.5, 2.0, 3.0):          # 조건 x + y = 3 위의 점 (t, 3 − t)
        print(f"({t}, {3 - t}) · f = {f(t, 3 - t):.2f}")
    ts = np.linspace(0, 3, 301)
    best = ts[np.argmin(f(ts, 3 - ts))]
    print(f"가장 작은 곳 ({best:.2f}, {3 - best:.2f}) · f = {f(best, 3 - best):.2f}")
    for x, y in ((1.5, 1.5), (1.0, 2.0)):
        gf, gg = np.array([2 * x, 2 * y]), np.array([1.0, 1.0])   # ∇f · ∇g
        print(f"({x}, {y}) · ∇f = {gf} · ∇g = {gg} · "
              f"나란한가? {bool(np.isclose(gf[0] * gg[1], gf[1] * gg[0]))}")
