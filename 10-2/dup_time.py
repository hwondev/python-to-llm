import timeit
from dup import has_dup_slow, has_dup_fast

for n in [1000, 2000, 4000]:
    nums = list(range(n))                        # 겹치는 값이 없어서 끝까지 다 봐요
    slow = min(timeit.repeat(lambda: has_dup_slow(nums), number=1, repeat=3))
    fast = min(timeit.repeat(lambda: has_dup_fast(nums), number=1, repeat=3))
    print(f"n = {n}   짝 비교 {slow:.4f}초   딕셔너리 {fast:.6f}초")
