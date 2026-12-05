import numpy as np

from report import load
from xy import make_xy

if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    wd = X[:, 1] == 0
    t, busy = X[wd, 0], cups[wd] >= 50
    rng = np.random.default_rng(0)
    for c in (27.1, 27.5, 27.9):
        ok = 0
        for _ in range(1000):                    # 기온을 조금씩 흔들어 천 번
            s = t + rng.normal(0, 0.3, len(t))
            ok += np.all((s >= c) == busy)       # 흔들어도 모든 날을 맞히나?
        print(f"{c}도 이상 → 바쁨 · 천 번 중 {ok}번 버텨요")
