import numpy as np
from sumsq import sum_sq_list, sum_sq_array

n = 10_000_000                                   # 이번엔 천만 개
print("리스트", sum_sq_list(range(n)))
print("배열  ", sum_sq_array(np.arange(n)))
