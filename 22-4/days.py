import numpy as np

from logit import fit_logit, proba
from report import load
from scale import standardize, unscale
from xy import make_xy


def bar(p):                                      # 확률을 열 칸 막대로
    n = round(p * 10)
    return "■" * n + "□" * (10 - n)


if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 45).astype(float)
    Z, mu, sd = standardize(X)
    coef = fit_logit(Z, y)
    for temp in range(18, 31, 2):
        new = (np.array([[temp, 0], [temp, 1]]) - mu) / sd  # 배울 때 쓴 평균 · 표준편차로
        p = proba(coef, new)
        print(f"{temp}도  평일 {p[0]:4.0%} {bar(p[0])}   주말 {p[1]:4.0%} {bar(p[1])}")
    w_temp, w_end, b = unscale(coef, mu, sd)                # 원래 단위로 되돌리기
    print(f"확률 50% 경계  평일 {-b / w_temp:.1f}도 · 주말 {-(b + w_end) / w_temp:.1f}도")
