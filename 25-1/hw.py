import numpy as np

from boost import Boost, weak
from grow import NAME
from logit import sigmoid
from report import load
from xy import make_xy

if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    y = 2 * (cups >= 50) - 1
    w = np.full(len(y), 1 / len(y))
    for r in range(8):                                      # ① 넷 → 여덟
        err, j, c, s = weak(X, y, w)
        a = 0.5 * np.log((1 - err) / err)
        h = np.where(X[:, j] >= c, s, -s)
        wrong = h != y
        w = w * np.exp(-a * y * h)
        w = w / w.sum()
        if r >= 4:                                          # 늘어난 네 라운드만
            print(f"① {r + 1}회 · {NAME[j]} {c:g} 이상? · 틀림 {err:.3f} · "
                  f"목소리 {a:.2f} · 틀린 날 무게 → {w[wrong].sum():.2f}")
    b = Boost(3).fit(X, (y + 1) / 2)                        # ② 대화창의 그루터기 세 개
    for t, wk in ((27.0, 1), (26.5, 0)):
        s = b.score(np.array([[t, wk]]))[0]
        print(f"② {t:g}도 {'주말' if wk else '평일'} · 점수 {s:+.2f} · "
              f"확률 {sigmoid(2 * s):.2f}")
