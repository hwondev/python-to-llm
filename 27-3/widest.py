import numpy as np

from margin import X, Y, margin


def widest(X, y, step=1):                        # 방향을 한 바퀴 돌리며 가장 넓은 길 찾기
    best = (-np.inf, None, None)
    for deg in np.arange(0, 360, step):
        w = np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg))])   # 길이 1인 방향
        p = X @ w                                # 그 방향으로 잰 위치
        lo, hi = p[y == -1].max(), p[y == 1].min()   # −1 쪽 끝 · +1 쪽 끝
        if hi - lo > best[0]:
            best = (hi - lo, w, -(lo + hi) / 2)  # 길 폭 · 방향 · 한가운데
    return best[1], best[2], best[0] / 2


if __name__ == "__main__":
    w, b, m = widest(X, Y)
    deg = np.degrees(np.arctan2(w[1], w[0]))
    print(f"방향 {deg:.0f}도 · w = {w.round(3)} · b = {b:.3f} · 마진 {m:.3f}")
    edge = np.isclose(Y * (X @ w + b), m)        # 길 가장자리에 닿은 점
    print("가장자리 점", X[edge].tolist())
    print(f"확인 · margin() = {margin(w, b, X, Y):.3f}")
