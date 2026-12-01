import numpy as np

from softmax import softmax


def cross_entropy(z, k):                         # 정답 k의 확률에 -log
    return -np.log(softmax(z)[k])


def ce_grad(z, k):                               # 손으로 구한 공식: p - y
    y = np.zeros(len(z))
    y[k] = 1.0                                   # 정답 칸만 1 (원-핫)
    return softmax(z) - y


if __name__ == "__main__":
    z = [2.0, 1.0, 0.1]
    for k in range(3):
        print(f"정답 {k}   확률 {softmax(z)[k]:.4f}   손실 {cross_entropy(z, k):.4f}")
    print("정답 0의 그래디언트 =", np.round(ce_grad(z, 0), 4))
