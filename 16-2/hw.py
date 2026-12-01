import numpy as np

from grad import grad


def f(p):                                        # 16-1 과제 — 변수가 세 개인 함수
    x, y, z = p
    return x * y + y * z + z * x


if __name__ == "__main__":
    p = np.array([1.0, 2.0, 3.0])
    g = grad(f, p)
    print(f"grad {np.round(g, 6)}   손 계산 (y + z, x + z, x + y) = (5, 4, 3)")
    print(f"f(p) = {f(p):.2f}   f(p - 0.1 * grad) = {f(p - 0.1 * g):.2f}")
