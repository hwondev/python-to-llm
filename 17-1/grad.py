import numpy as np

from partial import partial


def grad(f, p):                                  # 편미분을 변수 순서대로 모은 벡터
    return np.array([partial(f, p, i) for i in range(len(p))])


def bowl(p):
    x, y = p
    return x**2 + 3 * y**2


if __name__ == "__main__":
    for p in ([1.0, 1.0], [2.0, -1.0], [0.0, 0.0]):
        gx, gy = grad(bowl, p)
        print(f"p = {p}   grad ({gx:.6f}, {gy:.6f})   손 계산 ({2 * p[0]}, {6 * p[1]})")
