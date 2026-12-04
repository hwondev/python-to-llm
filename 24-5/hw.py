import numpy as np

from cvpred import cv_proba
from forest import Forest, bootstrap
from report import load
from roc import auc, roc_points
from tree import Tree
from xy import make_xy

if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 50).astype(float)
    for s in range(5):                                      # ① 씨앗만 바꾼 숲
        p = cv_proba(lambda: Forest(50, seed=s), X, y)
        print(f"① 씨앗 {s} · 처음 보는 날 {((p >= 0.5) == y).mean():.0%} · "
              f"넓이 {auc(roc_points(p, y)):.3f}")
    rng = np.random.default_rng(0)                          # ② shake.py와 같은 다섯 그루
    day = np.array([[24.0, 1.0]])
    ans = []
    for _ in range(5):
        i = bootstrap(rng, len(y))
        ans.append(Tree(depth=99).fit(X[i], y[i]).proba(day)[0])
    print("② " + " · ".join(f"{v:.2f}" for v in ans) + f" → 평균 {np.mean(ans):.2f}")
