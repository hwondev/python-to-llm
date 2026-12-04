import numpy as np

from logit import fit_logit
from report import load
from scale import standardize, unscale
from xy import make_xy


def boundary(X, y):                              # 표준화 계수와 확률 50% 경계 기온 (평일 · 주말)
    Z, mu, sd = standardize(X)
    coef = fit_logit(Z, y)
    w_temp, w_end, b = unscale(coef, mu, sd)
    return coef, -b / w_temp, -(b + w_end) / w_temp


if __name__ == "__main__":
    t, _ = load()
    X, cups = make_xy(t, "americano")
    y = (cups >= 50).astype(float)                          # ① 기준 50잔
    _, wd, we = boundary(X, y)
    print(f"① 50잔 이상  바쁜 날 {int(y.sum())}일  경계 평일 {wd:.1f}도 · 주말 {we:.1f}도")
    X, cups = make_xy(t, "tea")
    y = (cups >= 22).astype(float)                          # ② 차 22잔
    coef, wd, we = boundary(X, y)
    print(f"② tea 22잔 이상  바쁜 날 {int(y.sum())}일  표준화 계수 {np.round(coef, 2)}")
    print(f"   기온 계수가 마이너스 → 경계 평일 {wd:.1f}도 · 주말 {we:.1f}도보다 추우면 바빠요")
