import timeit
import numpy as np
from elim import solve_by_hand


def mults(n):                                    # 소거에서 곱셈을 몇 번 하나
    total = 0
    for k in range(n):
        for i in range(k + 1, n):
            total += (n - k) + 1                 # 줄 하나 빼기: 칸 n-k개 + 오른쪽 1개
    return total


for n in [10, 20, 40, 80, 160]:
    print(f"n={n:3}  곱셈 {mults(n):>9,}번   n³/3 = {n ** 3 // 3:>9,}")

n = 200
rng = np.random.default_rng(0)
A = rng.random((n, n))
b = rng.random(n)
hand = min(timeit.repeat(lambda: solve_by_hand(A, b), number=1, repeat=5))
fast = min(timeit.repeat(lambda: np.linalg.solve(A, b), number=10, repeat=5)) / 10
print(f"n={n}  손으로 {hand * 1000:.2f}밀리초   solve {fast * 1000:.3f}밀리초   {hand / fast:.0f}배")
