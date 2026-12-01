import timeit
import numpy as np

m = np.arange(1_000_000).reshape(1000, 1000)     # 천 줄 천 칸


def best(f, number=100):
    return min(timeit.repeat(f, number=number, repeat=5)) / number


t1 = best(lambda: m.T)                           # 전치 — strides만 바꾼 뷰
t2 = best(lambda: m.T.copy())                    # 전치한 걸 실제로 복사
print(f"m.T         {t1 * 1e6:10.2f}마이크로초")
print(f"m.T.copy()  {t2 * 1e6:10.2f}마이크로초   {t2 / t1:,.0f}배")
