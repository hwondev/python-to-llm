import math

import numpy as np

from dice import roll
from expect import E
from rv import die, total


def Var(dist):                                   # 분산 = (값 − 평균)²의 기댓값
    mu = E(dist)
    return sum((x - mu) ** 2 * p for x, p in dist.items())


if __name__ == "__main__":
    v = Var(die)
    print(f"Var(X) = {v} = {float(v):.4f}   표준편차 {math.sqrt(v):.4f}")
    r = roll(100_000)
    print(f"던져서     분산 {np.var(r):.4f}   표준편차 {np.std(r):.4f}")
    print("Var(S) =", Var(total), "  Var(X) + Var(X) =", v + v)
