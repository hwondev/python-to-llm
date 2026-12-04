import numpy as np

from compare import rmse
from models import Line, Pipe
from poly import Powers
from report import load
from ridge import Ridge, fit_ridge
from xy import make_xy

if __name__ == "__main__":
    X, y = make_xy(load()[0], "americano")
    tr = np.arange(len(y)) < 20                              # ① 앞 20일로 배우기 · 7차
    for lam in (0, 1, 3, 10):
        m = Pipe(Powers(7), Ridge(lam)).fit(X[tr], y[tr])
        print(f"① λ {lam:>2}   시험 오차 {rmse(m.predict(X[~tr]), y[~tr]):.2f}잔")
    m = Pipe(Powers(1), Line()).fit(X[tr], y[tr])
    print(f"   1차 직선 시험 오차 {rmse(m.predict(X[~tr]), y[~tr]):.2f}잔")
    A = np.array([[1.0, 1], [2, 1], [3, 1]])                 # ② 세 점 · λ 2
    print("② λ 2 → 기울기 · 절편", fit_ridge(A, np.array([2.0, 4, 6]), 2).round(2))
