import numpy as np

from knn import KNN, dist
from models import Scaler
from report import load
from xy import make_xy

if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 50).astype(float)
    q = np.array([[20.0, 0.0]])                  # ① 새 날 — 20도 · 평일
    s = Scaler().fit(X)
    for name, A, B in (("그대로", X, q), ("표준화", s.transform(X), s.transform(q))):
        near = np.argsort(dist(B, A)[0], kind="stable")[:5]
        days = " ".join(f"{X[i, 0]:.1f}{'주말' if X[i, 1] else '평일'}" for i in near)
        print(f"① {name} → {y[near].mean():.1f} · {days}")
    t = np.array([[20.0], [22], [25], [30], [31]])          # ② 다섯 날 · 새 날 26도
    m = KNN(3).fit(t, np.array([0.0, 0, 1, 1, 1]))
    print(f"② 거리 {np.abs(t[:, 0] - 26)} → k 3 확률 {m.proba(np.array([[26.0]]))[0]:.2f}")
