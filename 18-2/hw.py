import numpy as np

from dice import rng


def coin(n, reps=1_000):                         # 동전 n번 던진 앞면 비율을 reps번 모아요
    return (rng.random((reps, n)) < 0.5).mean(axis=1)


if __name__ == "__main__":
    for n in (100, 10_000):
        print(f"{n:>6,}번  흔들림 {coin(n).std():.4f}  0.5/√n {0.5 / np.sqrt(n):.4f}")
    print("흔들림 0.01 →", round((0.5 / 0.01) ** 2), "번")
