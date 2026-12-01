import random
import timeit
from selection import selection_sort
from merge import merge_sort

random.seed(1)
for n in [1000, 2000, 4000]:
    nums = list(range(n))
    random.shuffle(nums)                         # 카드처럼 섞어요
    sel = min(timeit.repeat(lambda: selection_sort(nums), number=1, repeat=3))
    mer = min(timeit.repeat(lambda: merge_sort(nums), number=1, repeat=3))
    std = min(timeit.repeat(lambda: sorted(nums), number=1, repeat=3))
    print(f"n = {n}   선택 {sel:.4f}초   병합 {mer:.4f}초   sorted {std:.6f}초")
