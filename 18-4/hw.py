from ci import ci
from dice import roll


def cover(n, k, reps=10_000):                    # n번씩 던져 ± k 표준오차 구간이 3.5를 잡은 비율
    return sum(lo <= 3.5 <= hi for lo, hi in (ci(roll(n), k) for _ in range(reps))) / reps


if __name__ == "__main__":
    for k in (1, 2, 3):
        print(f"30번씩 · k = {k}     잡은 비율 {cover(30, k):.1%}")
    for k in (2, 2.78):
        print(f" 5번씩 · k = {k:<4}  잡은 비율 {cover(5, k):.1%}")
