import numpy as np

from compare import rmse
from cv import folds
from models import Line, Logistic, Majority, Pipe, Scaler
from report import load
from xy import make_xy


def accuracy(y_hat, y):                          # 맞힌 날의 비율
    return np.mean(y_hat == y)


def cross_val(make, X, y, score, k=5):           # 모델 종류와 상관없이 번갈아 시험
    f = folds(len(y), k)
    out = []
    for i in range(k):
        te = f == i
        model = make().fit(X[~te], y[~te])      # 묶음마다 새 모델
        out.append(score(model.predict(X[te]), y[te]))
    return np.array(out)


if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    busy = (cups >= 45).astype(float)
    e = cross_val(Line, X, cups, rmse)
    print("직선 · 잔 수     시험 오차", np.round(e, 1), f"평균 {e.mean():.2f}잔")
    a = cross_val(lambda: Pipe(Scaler(), Logistic()), X, busy, accuracy)
    print("로지스틱 · 바쁨  정확도  ", np.round(a, 2), f"평균 {a.mean():.0%}")
    m = cross_val(Majority, X, busy, accuracy)
    print("많은 쪽 찍기      정확도  ", np.round(m, 2), f"평균 {m.mean():.0%}")
