import numpy as np


def make_points(n, seed=0):                      # y = 2x + 1에 잡음을 섞은 점 n개
    rng = np.random.default_rng(seed)
    x = rng.uniform(-1, 1, n)
    y = 2 * x + 1 + rng.normal(0, 0.3, n)
    return x, y


def loss(w, b, x, y):                            # 평균 제곱 오차
    return np.mean((w * x + b - y) ** 2)


def grad(w, b, x, y):                            # w 쪽, b 쪽 기울기
    err = w * x + b - y
    return 2 * np.mean(err * x), 2 * np.mean(err)


if __name__ == "__main__":
    x, y = make_points(1000)
    w, b = 0.0, 0.0
    for step in range(1, 201):
        gw, gb = grad(w, b, x, y)                # 점 1000개를 모두 보고 한 걸음
        w, b = w - 0.5 * gw, b - 0.5 * gb
        if step in (1, 5, 10, 50, 200):
            L = loss(w, b, x, y)
            print(f"{step:>3}걸음  w = {w:.4f}  b = {b:.4f}  손실 {L:.4f}  본 점 {step * 1000:>6}개")
