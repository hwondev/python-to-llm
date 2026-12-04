import numpy as np

from knn import KNN, dist
from models import Scaler
from report import load
from xy import make_xy


def test_same_five():                            # ① 20도 평일 — 두 방식의 이웃이 같아요
    X, _ = make_xy(load()[0], "americano")
    q, s = np.array([[20.0, 0.0]]), Scaler().fit(X)
    raw = np.argsort(dist(q, X)[0], kind="stable")[:5]
    sc = np.argsort(dist(s.transform(q), s.transform(X))[0], kind="stable")[:5]
    assert (raw == sc).all() and (X[raw, 1] == 0).all()


def test_tie_both_in():                          # ② 4도 동점 둘이 모두 k 3 안 → 0.67
    m = KNN(3).fit(np.array([[20.0], [22], [25], [30], [31]]), np.array([0.0, 0, 1, 1, 1]))
    assert round(m.proba(np.array([[26.0]]))[0], 2) == 0.67
