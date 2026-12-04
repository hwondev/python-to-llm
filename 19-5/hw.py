import math
from collections import Counter

from cross import cross_entropy
from diff import central
from kl import kl
from names import names

true = [0.7, 0.3]


def loss(q):
    return cross_entropy(true, [q, 1 - q])


def run(lr, steps=6):                            # 19-4 learn.py를 학습률만 바꿔서
    q = 0.5
    for step in range(steps):
        if not 0 < q < 1:
            print(f"  {step}걸음  q = {q:.4f}  확률이 아니에요 → 멈춰요")
            return
        print(f"  {step}걸음  q = {q:.4f}  KL {kl(true, [q, 1 - q]):.4f}")
        q -= lr * central(loss, q)


first = Counter(name[0] for name in names)
ratios = [k / len(names) for k in first.values()]

if __name__ == "__main__":
    print("① 학습률 0.2"); run(0.2, 4)
    print("① 학습률 0.5"); run(0.5)
    print(f"② KL(첫 글자 ‖ 고르게) {kl(ratios, [1 / 24] * 24):.4f}  log 24 − 2.9154 = {math.log(24) - 2.9154:.4f}")
