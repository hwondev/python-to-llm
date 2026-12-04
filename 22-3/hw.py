import numpy as np

from gdreg import gd, mse
from linreg import add_ones
from report import load
from scale import standardize, unscale
from xy import make_xy

if __name__ == "__main__":
    t, _ = load()
    X, y = make_xy(t, "americano")
    Z, mu, sd = standardize(X)
    B = add_ones(Z)
    for lr in (0.5, 0.8):                                   # ① 한계 0.7778 아래와 위
        c = gd(B, y, lr, 10)
        print(f"① 학습률 {lr}  10걸음  표준화 {np.round(c, 2)}  손실 {mse(c, B, y):.2f}")
    F = X.copy()
    F[:, 0] = X[:, 0] * 1.8 + 32                            # ② 기온을 화씨로
    Zf, muf, sdf = standardize(F)
    c = gd(add_ones(Zf), y, 0.1, 100)
    print("② 화씨  표준화", np.round(c, 2), " 원래 단위", np.round(unscale(c, muf, sdf), 3))
