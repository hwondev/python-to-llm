import math

import numpy as np

from deriv import derivative
from grad import bowl, grad


def unit(deg):                                   # 각도 → 길이 1인 방향
    a = math.radians(deg)
    return np.array([math.cos(a), math.sin(a)])


def slope_along(f, p, u):                        # 방향 u로 걸을 때의 기울기
    return derivative(lambda t: f(p + t * u), 0.0)


if __name__ == "__main__":
    p = np.array([1.0, 1.0])
    g = grad(bowl, p)
    for deg in range(0, 360, 45):
        u = unit(deg)
        print(f"{deg:3d}°   걸어서 잰 기울기 {slope_along(bowl, p, u):7.3f}   grad · u {g @ u:7.3f}")
