import numpy as np

from bowl2 import grad
from momentum import heavy_ball


def steps_to_bottom(path):                       # 바닥 0.001 안에 처음 들어온 걸음
    return next(n for n, p in enumerate(path) if np.linalg.norm(p) < 0.001)


if __name__ == "__main__":
    for beta in (0.0, 0.3, 0.5, 0.7, 0.9):
        path = heavy_ball(grad, np.array([10.0, 1.0]), 0.09, beta, 3000)
        print(f"beta {beta}  바닥 0.001 안까지 {steps_to_bottom(path):>3}걸음")
