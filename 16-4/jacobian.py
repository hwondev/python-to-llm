import math

import numpy as np

from grad import grad


def jacobian(F, p):                              # 출력마다 grad 하나 → 행으로 쌓기
    m = len(F(p))
    return np.array([grad(lambda q: F(q)[i], p) for i in range(m)])


def polar(p):                                    # (r, θ) → (x, y)
    r, t = p
    return np.array([r * math.cos(t), r * math.sin(t)])


if __name__ == "__main__":
    p = np.array([2.0, math.pi / 6])             # r = 2, θ = 30°
    r, t = p
    hand = np.array([[math.cos(t), -r * math.sin(t)],
                     [math.sin(t), r * math.cos(t)]])
    print("jacobian(polar, p) =")
    print(np.round(jacobian(polar, p), 6))
    print("손 계산 =")
    print(np.round(hand, 6))
