import math

import numpy as np

from entropy import entropy


def cross_entropy(p, q):                         # 진짜 확률 p로 일어나는 일을, 모델 q의 놀람으로 재요
    p, q = np.array(p, dtype=float), np.array(q, dtype=float)
    seen = p > 0                                 # 일어나지 않는 일은 빼요
    if np.any(q[seen] == 0):
        return math.inf                          # 일어나는 일에 확률 0 → 놀람 무한대
    return float(np.sum(p[seen] * np.log(1 / q[seen])))


if __name__ == "__main__":
    true = [0.7, 0.3]                            # 진짜 동전: 앞면 0.7
    for q in (0.5, 0.6, 0.7, 0.8, 0.9, 0.99):
        print(f"모델 앞면 {q:<4}  교차 엔트로피 {cross_entropy(true, [q, 1 - q]):.4f}")
    print(f"진짜 동전의 엔트로피        {entropy(true):.4f}")
