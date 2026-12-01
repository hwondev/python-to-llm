from fractions import Fraction

import numpy as np

rng = np.random.default_rng(0)
bag = np.array(["빨강"] * 3 + ["파랑"] * 2)       # 빨간 공 3개 · 파란 공 2개


def two_red(n):                                  # 넣지 않고 두 번 꺼내기를 n번
    hits = 0
    for _ in range(n):
        x = rng.choice(bag, size=2, replace=False)
        hits += np.all(x == "빨강")
    return hits / n


if __name__ == "__main__":
    p = Fraction(3, 5) * Fraction(2, 4)          # 곱셈 법칙
    print("세어서 3/5 × 2/4 =", p, "=", float(p))
    print("던져서", two_red(20_000))
