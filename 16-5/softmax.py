import numpy as np


def softmax(z):                                  # 점수 → 확률(모두 더하면 1)
    z = np.array(z, dtype=float)
    e = np.exp(z - z.max())                      # 가장 큰 점수를 빼서 넘침을 막아요
    return e / e.sum()


if __name__ == "__main__":
    z = [2.0, 1.0, 0.1]
    p = softmax(z)
    print("점수 z   =", z)
    print("확률 p   =", np.round(p, 4))
    print("합       =", round(p.sum(), 6))
    print("z + 100  =", np.round(softmax(np.array(z) + 100), 4))
