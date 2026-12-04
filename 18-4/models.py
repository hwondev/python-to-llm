from dice import rng


def answers(p, n):                               # 정확도 p인 모델이 n문제를 풀면 → 맞힘 1 · 틀림 0
    return (rng.random(n) < p).astype(int)
