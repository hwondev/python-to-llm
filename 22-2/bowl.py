import numpy as np

from gdreg import gd, mse
from linreg import add_ones
from report import load
from scale import standardize
from xy import make_xy


def curvature(A):                                # 손실 그릇이 굽은 정도 — 2AᵀA / n의 고유값 (20-2)
    return np.linalg.eigvalsh(2 * A.T @ A / len(A))


if __name__ == "__main__":
    t, _ = load()
    X, y = make_xy(t, "americano")
    for name, A in (("원래 단위", add_ones(X)), ("표준화   ", add_ones(standardize(X)[0]))):
        lam = curvature(A)
        eig = " · ".join(f"{v:,.2f}" for v in lam)
        print(f"{name}  고유값 {eig}  조건수 {lam.max() / lam.min():,.1f}  학습률 한계 {2 / lam.max():.4f}")
    A = add_ones(X)
    for lr in (0.001, 0.0025):
        print(f"원래 단위  학습률 {lr}  10걸음 손실 {mse(gd(A, y, lr, 10), A, y):,.1f}")
