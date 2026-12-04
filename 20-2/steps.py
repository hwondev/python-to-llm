import numpy as np

from bowl2 import descend


def count(big):                                  # 굽은 정도 2와 big · 가장 좋은 학습률로 몇 걸음?
    M = np.diag([2.0, big])
    lr = 2 / (2 + big)
    path = descend(lambda p: M @ p, np.array([10.0, 1.0]), lr, 2000)
    return next(n for n, p in enumerate(path) if np.linalg.norm(p) < 0.001)


if __name__ == "__main__":
    for big in (2, 20, 200):
        print(f"굽은 정도 2 · {big:<3}  조건수 {big / 2:>5.0f}  바닥 0.001 안까지 {count(big):>3}걸음")
