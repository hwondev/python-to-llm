import numpy as np

from compare import rmse
from models import Pipe
from poly import Powers
from report import load
from ridge import Ridge
from xy import make_xy

if __name__ == "__main__":
    X, y = make_xy(load()[0], "americano")
    tr = np.arange(len(y)) < 15                  # 앞 15일로 배우고 뒤 45일로 시험 · 7차
    print("    λ   배운 오차   시험 오차   가장 큰 계수")
    for lam in (0, 0.01, 0.1, 1, 10):
        m = Pipe(Powers(7), Ridge(lam)).fit(X[tr], y[tr])
        a = rmse(m.predict(X[tr]), y[tr])
        b = rmse(m.predict(X[~tr]), y[~tr])
        big = np.abs(m.model.coef[:-1]).max()    # 절편을 뺀 계수 중 가장 큰 크기
        print(f"{lam:>5}   {a:6.2f}잔   {b:6.2f}잔   {big:8.1f}")
