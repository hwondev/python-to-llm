from fractions import Fraction

import numpy as np

from dice import roll
from hw import pairs


def given(A, B):                                 # P(A | B) = B 안에서 A가 차지하는 비율
    inB = [(a, b) for a, b in pairs if B(a, b)]
    return Fraction(sum(1 for a, b in inB if A(a, b)), len(inB))


def ten(a, b):                                   # 조건 B: 합이 10 이상
    return a + b >= 10


if __name__ == "__main__":
    a, b = roll(100_000), roll(100_000)
    keep = a + b >= 10                           # 조건에 맞는 판만 남겨요
    print("합이 10 이상인 판:", np.sum(keep), "/", len(a))
    for name, A in [("왼쪽 눈이 6 ", lambda a, b: a == 6),
                    ("두 눈이 같음", lambda a, b: a == b)]:
        p = given(A, ten)
        sim = np.mean(A(a[keep], b[keep]))       # 남긴 판 안에서의 비율
        print(f"{name} | 합 10 이상   {str(p):>3} = {float(p):.4f}   던져서 {sim:.4f}")
