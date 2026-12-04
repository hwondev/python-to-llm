import numpy as np

from dice import roll
from rv import die, total


def E(dist):                                     # 기댓값 = 값 × 확률을 모두 더하기
    return sum(x * p for x, p in dist.items())


if __name__ == "__main__":
    print("E[X] =", E(die), "=", float(E(die)))
    for n in (10, 1_000, 100_000):
        print(f"{n:>7,}번 던진 평균  {np.mean(roll(n)):.4f}")
    print("E[S] =", E(total), "  E[X] + E[X] =", E(die) + E(die))
