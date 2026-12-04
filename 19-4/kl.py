import math

import numpy as np

from cross import cross_entropy
from entropy import entropy


def kl(p, q):                                    # KL 발산: 진짜 p 대신 모델 q를 믿어서 더 놀라는 양
    p, q = np.array(p, dtype=float), np.array(q, dtype=float)
    seen = p > 0
    if np.any(q[seen] == 0):
        return math.inf                          # 일어나는 일에 모델이 0 → 무한대
    total = float(np.sum(p[seen] * np.log(p[seen] / q[seen])))
    return max(total, 0.0)                       # 계산 오차로 생기는 아주 작은 음수(−0.0000)를 막아요


if __name__ == "__main__":
    true = [0.7, 0.3]
    for q in (0.5, 0.6, 0.7, 0.8, 0.9, 0.99):
        print(f"모델 앞면 {q:<4}  KL {kl(true, [q, 1 - q]):.4f}")
    ce, h = cross_entropy(true, [0.5, 0.5]), entropy(true)
    print(f"교차 엔트로피 − 엔트로피 = {ce:.6f} − {h:.6f} = {ce - h:.6f}")
