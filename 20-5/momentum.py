import numpy as np

from bowl2 import grad, loss


def heavy_ball(grad, p, lr, beta, steps):        # 모멘텀 — 지난 걸음의 속도를 beta만큼 남겨요
    v = np.zeros_like(p)
    path = [p]
    for _ in range(steps):
        v = beta * v - lr * grad(p)              # 새 속도 = 남긴 속도 + 이번 기울기 걸음
        p = p + v
        path.append(p)
    return np.array(path)


if __name__ == "__main__":
    path = heavy_ball(grad, np.array([10.0, 1.0]), 0.09, 0.5, 30)
    for step in (0, 1, 2, 3, 4, 10, 20, 30):
        x, y = path[step]
        print(f"{step:>2}걸음  x = {x:7.4f}  y = {y:7.4f}  손실 {loss(path[step]):8.4f}")
