import timeit
from square import square
from fast import matmul_fast

for n in [100, 200]:
    M = square(n)
    slow = min(timeit.repeat(lambda: M @ M, number=1, repeat=3))
    fast = min(timeit.repeat(lambda: matmul_fast(M, M), number=1, repeat=3))
    print(f"n = {n}   M @ M {slow:.4f}초   matmul_fast {fast:.4f}초   {slow / fast:.1f}배")
print(f"곱셈 {n ** 3:,}번에 {fast:.4f}초 → 1초에 {n ** 3 / fast:,.0f}번쯤")
