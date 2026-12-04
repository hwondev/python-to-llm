import numpy as np

from dice import rng


def screen(n):                                   # n명을 검사해 봐요
    sick = rng.random(n) < 0.01                  # 1%가 병
    pos = np.where(sick, rng.random(n) < 0.99, rng.random(n) < 0.05)
    return sick, pos


if __name__ == "__main__":
    print("만 명이면  병 100명 → 양성 99명 · 건강 9,900명 → 양성 495명")
    print(f"양성 594명 중 병 99명 → {99 / 594:.4f}")
    for n in (1_000, 1_000_000):
        sick, pos = screen(n)
        print(f"{n:>9,}명  양성 {pos.sum():>6,}명  그중 병 {(sick & pos).sum():>5,}명  비율 {np.mean(sick[pos]):.4f}")
