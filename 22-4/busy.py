import numpy as np

from linreg import fit, predict
from logit import fit_logit, log_loss, proba
from report import load
from scale import standardize
from xy import make_xy

if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 45).astype(float)                          # 45잔 이상 팔린 날 = 1
    print(f"바쁜 날 {int(y.sum())}일 / {len(y)}일")
    Z, mu, sd = standardize(X)
    for steps in (0, 10, 100, 1000):
        coef = fit_logit(Z, y, 0.5, steps)
        loss = log_loss(proba(coef, Z), y)
        print(f"{steps:>5}걸음  계수 {np.round(coef, 2)}  로그 손실 {loss:.3f}")
    miss = np.sum((proba(coef, Z) >= 0.5) != y)             # 확률 0.5 이상이면 바쁨
    line = np.sum((predict(fit(X, cups), X) >= 45) != y)    # 직선 예측이 45잔 이상이면 바쁨
    print(f"로지스틱  틀린 날 {miss}일 · 직선 + 45잔 기준  틀린 날 {line}일")
