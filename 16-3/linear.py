import numpy as np

from jacobian import jacobian

A = np.array([[1.0, 2.0, 0.0],
              [0.0, -1.0, 3.0]])


def layer(x):                                    # 층의 곱하기 부분 · 3개 → 2개
    return A @ np.array(x)


def square(x):                                   # 원소마다 제곱 · 3개 → 3개
    return np.array(x) ** 2


if __name__ == "__main__":
    x = np.array([1.0, 2.0, 3.0])
    print("jacobian(layer, x) =")
    print(np.round(jacobian(layer, x), 6))
    print("jacobian(square, x) =")
    print(np.round(jacobian(square, x), 6))
