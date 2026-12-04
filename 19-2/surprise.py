import math


def surprise(p):                                 # 확률 p인 일이 일어났을 때의 놀람
    return math.log(1 / p)                       # = −log p


if __name__ == "__main__":
    for p in (1, 0.9, 0.5, 0.1, 0.01):
        print(f"확률 {p:<4}  놀람 {surprise(p):.3f}")
