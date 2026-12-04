from ci import ci
from dice import roll


def cover(n, reps=10_000):                       # 구간이 진짜 평균 3.5를 잡은 비율
    return sum(lo <= 3.5 <= hi for lo, hi in (ci(roll(n)) for _ in range(reps))) / reps


if __name__ == "__main__":
    for n in (5, 10, 30, 100):
        print(f"주사위 {n:>3}번씩 · 실험 10,000번  잡은 비율 {cover(n):.1%}")
