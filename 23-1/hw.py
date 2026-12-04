import numpy as np

from compare import rmse
from evaluate import accuracy, cross_val
from models import Line, Pipe, Scaler
from report import load
from xy import make_xy


class Mean:                                      # 늘 배운 기록의 평균 잔 수를 답해요
    def fit(self, X, y):
        self.value = y.mean()
        return self

    def predict(self, X):
        return np.full(len(X), self.value)


def at_half(y_hat, y):                           # 0.5 이상이면 바쁨으로 보고 정확도
    return accuracy((y_hat >= 0.5).astype(float), y)


if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    e = cross_val(Mean, X, cups, rmse)
    print("① 평균만 답하기  시험 오차", np.round(e, 1), f"평균 {e.mean():.2f}잔")
    busy = (cups >= 45).astype(float)
    a = cross_val(lambda: Pipe(Scaler(), Line()), X, busy, at_half)
    print("② 직선 파이프    정확도  ", np.round(a, 2), f"평균 {a.mean():.0%}")
