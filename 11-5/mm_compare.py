import math
import timeit
import numpy as np
from square import square
from fast import matmul_fast

n = 200
M = square(n)                                    # 10단원의 리스트 행렬
A = np.array(M.rows)                             # 같은 숫자 · int64 배열
F = A.astype(np.float64)                         # 같은 숫자 · float64 배열
print(np.array_equal(np.array(matmul_fast(M, M).rows), A @ A))   # 답이 같은지 먼저


def best(f, number):
    return min(timeit.repeat(f, number=number, repeat=5)) / number


times = [("list", best(lambda: matmul_fast(M, M), 1)),
         ("int64", best(lambda: A @ A, 10)),
         ("float64", best(lambda: F @ F, 100))]
for name, t in times:
    print(f"{name:8} {t:10.6f}초   {times[0][1] / t:7,.0f}배")
for name, t in times:                            # 막대 한 칸 = 1초에 곱셈 열 배
    rate = n ** 3 / t
    print(f"{name:8} {'█' * round(math.log10(rate))}  {rate:,.0f}번/초")
