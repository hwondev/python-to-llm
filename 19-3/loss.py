import math

from cross import cross_entropy

heads, n = 7, 10                                 # 19-1의 동전: 10번 중 앞면 7번


def loss(p):                                     # 19-1 nll.py의 손실(음의 로그 가능도 평균)
    return -(heads * math.log(p) + (n - heads) * math.log(1 - p)) / n


if __name__ == "__main__":
    for q in (0.5, 0.6, 0.7, 0.8):
        ce = cross_entropy([heads / n, 1 - heads / n], [q, 1 - q])
        print(f"모델 앞면 {q}  19-1 손실 {loss(q):.4f}  교차 엔트로피 {ce:.4f}")
