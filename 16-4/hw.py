import numpy as np

from jacobian import jacobian


def F(p):                                        # 16-3 과제 — 입력 2개 → 출력 3개
    x, y = p
    return np.array([x * y, x + y, x**2])


if __name__ == "__main__":
    p = np.array([2.0, 3.0])
    J = jacobian(F, p)
    print("J =")
    print(np.round(J, 6))
    print("손 계산 [[y, x], [1, 1], [2x, 0]] =", [[3, 2], [1, 1], [4, 0]])
    d = np.array([0.01, 0.01])
    print("F(p + d)       =", np.round(F(p + d), 6))
    print("F(p) + J @ d   =", np.round(F(p) + J @ d, 6))
