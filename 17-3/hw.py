from fractions import Fraction

import numpy as np

from dice import rng, roll

pairs = [(a, b) for a in range(1, 7) for b in range(1, 7)]   # (왼쪽 a, 오른쪽 b) 36쌍


def P(event):                                    # 세어서 구한 확률
    return Fraction(sum(1 for a, b in pairs if event(a, b)), 36)


def two_colors(n):                               # 넣지 않고 두 번 꺼내 색이 다른 비율
    bag = np.array(["빨강"] * 3 + ["파랑"] * 2)
    hits = 0
    for _ in range(n):
        x = rng.choice(bag, size=2, replace=False)
        hits += x[0] != x[1]
    return hits / n


if __name__ == "__main__":
    a, b = roll(100_000), roll(100_000)
    p1 = P(lambda a, b: a == b and a + b == 8) / P(lambda a, b: a + b == 8)
    keep = a + b == 8
    print(f"① 두 눈이 같음 | 합 8   {p1}   던져서 {np.mean(a[keep] == b[keep]):.4f}")
    A, B = P(lambda a, b: a % 2 == 0), P(lambda a, b: (a + b) % 2 == 0)
    both = P(lambda a, b: a % 2 == 0 and (a + b) % 2 == 0)
    print(f"② 함께 {both}  곱 {A * B}  독립 {both == A * B}")
    p3 = Fraction(3, 5) * Fraction(2, 4) + Fraction(2, 5) * Fraction(3, 4)
    print(f"③ 두 색이 다름   {p3}   던져서 {two_colors(20_000):.4f}")
