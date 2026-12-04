from cross import cross_entropy
from diff import central
from kl import kl

true = [0.7, 0.3]                                # 진짜 동전(모델은 몰라요)


def loss(q):                                     # 모델 q의 교차 엔트로피 손실
    return cross_entropy(true, [q, 1 - q])


q, lr = 0.5, 0.1                                 # 공정한 동전에서 출발 · 학습률 0.1
for step in range(21):
    if step in (0, 1, 2, 3, 5, 10, 20):
        print(f"{step:>2}걸음  q = {q:.4f}  손실 {loss(q):.4f}  KL {kl(true, [q, 1 - q]):.4f}")
    q -= lr * central(loss, q)                   # 기울기 반대쪽으로 한 걸음 (15단원)
