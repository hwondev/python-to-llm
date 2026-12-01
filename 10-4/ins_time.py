import random
import timeit
from insertion import insertion_sort

random.seed(1)
for n in [1000, 2000, 4000]:
    nums = list(range(n))
    random.shuffle(nums)
    mixed = min(timeit.repeat(lambda: insertion_sort(nums), number=1, repeat=3))
    done = sorted(nums)                          # 이미 정렬된 리스트
    tidy = min(timeit.repeat(lambda: insertion_sort(done), number=1, repeat=3))
    print(f"n = {n}   섞인 것 {mixed:.4f}초   정렬된 것 {tidy:.6f}초")
