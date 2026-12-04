import numpy as np


def entropy(probs):                              # 놀람의 평균 = 엔트로피
    p = np.array([x for x in probs if x > 0])    # 확률 0인 일은 일어나지 않아요
    return float(np.sum(p * np.log(1 / p)))      # Σ 확률 × 놀람


if __name__ == "__main__":
    for h in (0.5, 0.7, 0.9, 0.99, 1.0):
        print(f"앞면 {h:<4}  엔트로피 {entropy([h, 1 - h]):.4f}")
    print(f"공정한 주사위   {entropy([1 / 6] * 6):.4f}  (log 6 = {np.log(6):.4f})")
    print(f"찌그러진 주사위 {entropy([0.5, 0.2, 0.1, 0.1, 0.05, 0.05]):.4f}")
