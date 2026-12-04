import numpy as np

from cv import folds


def cv_proba(make, X, y, k=5):                   # 날마다 그날을 안 본 모델의 확률
    f = folds(len(y), k)
    p = np.zeros(len(y))
    for i in range(k):
        te = f == i
        p[te] = make().fit(X[~te], y[~te]).proba(X[te])
    return p
