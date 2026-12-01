import timeit
import numpy as np
from sumsq import sum_sq_list, sum_sq_array

nums = list(range(1_000_000))
a = np.arange(1_000_000)
t1 = min(timeit.repeat(lambda: sum_sq_list(nums), number=1, repeat=5))
t2 = min(timeit.repeat(lambda: sum_sq_array(a), number=1, repeat=5))
print(f"리스트 {t1:.4f}초   배열 {t2:.5f}초   {t1 / t2:.0f}배")
print("답", sum_sq_list(nums), sum_sq_array(a))
