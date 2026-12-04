import sys

from bars import bars
from dice import roll

shape = {1: (0.5, 6.5, 6), 2: (0.75, 6.25, 11), 10: (1.95, 5.25, 11)}   # 칸 나누기

if __name__ == "__main__":
    n = int(sys.argv[1])                         # 주사위 몇 개의 평균?
    print(f"주사위 {n}개 평균 · 10,000번")
    bars(roll((10_000, n)).mean(axis=1), *shape[n])
