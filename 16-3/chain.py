import math

import numpy as np

from jacobian import jacobian, polar
from linear import square


def both(p):                                     # 극좌표 → (x, y) → 원소마다 제곱
    return square(polar(p))


if __name__ == "__main__":
    p = np.array([2.0, math.pi / 6])
    direct = jacobian(both, p)
    product = jacobian(square, polar(p)) @ jacobian(polar, p)
    print("한 번에 =")
    print(np.round(direct, 4))
    print("따로 구해 곱하기 =")
    print(np.round(product, 4))
