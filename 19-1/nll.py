import numpy as np

from diff import central

heads, n = 7, 10


def loss(p):                                     # 음의 로그 가능도 평균 — 작을수록 그럴듯해요
    return -(heads * np.log(p) + (n - heads) * np.log(1 - p)) / n


if __name__ == "__main__":
    for p in (0.5, 0.6, 0.7, 0.8):
        print(f"p = {p}  손실 {loss(p):.4f}  기울기 {central(loss, p):+.4f}")
