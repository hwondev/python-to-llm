import timeit
import numpy as np
from square import square
from fast import matmul_fast


def best(f, number):
    return min(timeit.repeat(f, number=number, repeat=5)) / number


print("단위 · 마이크로초 (백만분의 1초)")
for n in [2, 10, 50, 200]:                       # 크기를 바꿔 가며
    M = square(n)
    F = np.array(M.rows, dtype=np.float64)
    t_list = best(lambda: matmul_fast(M, M), 3)
    t_np = best(lambda: F @ F, 1000)
    us = 1_000_000                               # 1초 = 백만 마이크로초
    print(f"n = {n:3}   리스트 {t_list * us:9,.1f}   넘파이 {t_np * us:6,.1f}   {t_list / t_np:6,.0f}배")
