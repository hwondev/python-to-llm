from fractions import Fraction

import numpy as np

from dice import roll
from expect import E

prize = {6: 4000, 5: 1000}                       # 6 → 4,000원 · 5 → 1,000원 · 나머지 0원


def gain(x):                                     # 한 판에 1,000원을 내요
    return prize.get(x, 0) - 1000


if __name__ == "__main__":
    g = {}
    for x in range(1, 7):                        # 같은 손익끼리 확률을 모아요
        g[gain(x)] = g.get(gain(x), 0) + Fraction(1, 6)
    print("손익 분포  " + "  ".join(f"{k:,}원:{p}" for k, p in g.items()))
    print("기댓값", E(g), "=", round(float(E(g)), 2), "원")
    r = roll(100_000)
    money = np.cumsum([gain(x) for x in r])      # 판마다 쌓인 손익
    for n in (10, 1_000, 100_000):
        m = money[n - 1]
        print(f"{n:>7,}판 뒤  합계 {m:>12,}원  한 판 평균 {m / n:>8.2f}원")
