import numpy as np

from margin import X, Y
from report import load
from street import gap
from widest import widest
from xy import make_xy

if __name__ == "__main__":
    Xc, cups = make_xy(load()[0], "americano")
    we = Xc[:, 1] == 1                                      # ① 주말 16일
    t, y = Xc[we, 0], np.where(cups[we] >= 50, 1, -1)
    lo, hi = t[y == -1].max(), t[y == 1].min()
    print(f"① 주말 {len(t)}일 · 한가 쪽 끝 {lo}도 · 바쁨 쪽 끝 {hi}도 · "
          f"한가운데 {(lo + hi) / 2:.1f}도 · 양쪽으로 {(hi - lo) / 2:+.1f}도")
    cuts = (26.8, 27.1, 27.3, 27.5, 27.7, 27.9)             # street.py의 자리 여섯 곳
    print(f"① 여섯 자리 모두 음수? {all(gap(t, y, c) < 0 for c in cuts)}")
    X2, Y2 = np.vstack([X, [2, 2]]), np.append(Y, -1)       # ② 점 (2, 2) 더하기
    w, b, m = widest(X2, Y2)
    edge = np.isclose(Y2 * (X2 @ w + b), m)
    print(f"② 방향 {np.degrees(np.arctan2(w[1], w[0])):.0f}도 · b = {b:.3f} · 마진 {m:.3f}")
    print("② 가장자리 점", X2[edge].tolist())
