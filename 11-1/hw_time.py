import random
import timeit
import merge
import merge_fast

random.seed(1)
nums = list(range(4000))
random.shuffle(nums)


def best(f):                                     # 열 번씩 다섯 묶음 재서 가장 빠른 값
    return min(timeit.repeat(f, number=10, repeat=5)) / 10


old = best(lambda: merge.merge_sort(nums))
new = best(lambda: merge_fast.merge_sort(nums))
print(f"고치기 전 {old:.4f}초   고친 뒤 {new:.4f}초   {old / new:.2f}배")
