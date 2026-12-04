from math import comb

import numpy as np


def phi(v):                                      # 2차 커널이 몰래 쓰는 새 특징 여섯 개
    x1, x2 = v
    r = np.sqrt(2)
    return np.array([1, r * x1, r * x2, x1 ** 2, r * x1 * x2, x2 ** 2])


if __name__ == "__main__":
    x, z = np.array([1.0, 2.0]), np.array([3.0, 1.0])
    print("φ(x) =", phi(x).round(3))
    print("φ(z) =", phi(z).round(3))
    print(f"새 공간에서 내적 φ(x)·φ(z) = {phi(x) @ phi(z):.1f}")
    print(f"커널 (x·z + 1)² = ({x @ z:.0f} + 1)² = {(x @ z + 1) ** 2:.1f}")
    for d, p in ((2, 2), (10, 2), (10, 3), (100, 3)):
        print(f"특징 {d}개 · {p}차 → 새 특징 {comb(d + p, p):,}개 · 커널은 내적 한 번")
