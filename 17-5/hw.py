from fractions import Fraction

import numpy as np

from bayes import positive, posterior
from dice import rng


def screen(n, rate):                             # count.py의 screen에 기저율 rate를 넣었어요
    sick = rng.random(n) < rate
    pos = np.where(sick, rng.random(n) < 0.99, rng.random(n) < 0.05)
    return sick, pos


if __name__ == "__main__":
    rare = {"병": Fraction(1, 1000), "건강": Fraction(999, 1000)}
    p = posterior(rare, positive)
    print(f"① P(병 | 양성) = {p['병']} = {float(p['병']):.4f}")
    sick, pos = screen(1_000_000, 0.001)
    print(f"   백만 명  양성 {pos.sum():,}명  그중 병 {(sick & pos).sum():,}명  비율 {np.mean(sick[pos]):.4f}")
    q = posterior(p, positive)
    print(f"② 한 번 더 양성  {q['병']} = {float(q['병']):.4f}")
    bag = posterior({"A": Fraction(1, 2), "B": Fraction(1, 2)}, {"A": Fraction(3, 4), "B": Fraction(1, 4)})
    print("③ 빨강이면  P(A) =", bag["A"])
