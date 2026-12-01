import cProfile
import pstats
import random
from merge_fast import merge_sort

random.seed(1)
nums = list(range(4000))
random.shuffle(nums)
with cProfile.Profile() as pr:
    merge_sort(nums)
pstats.Stats(pr).sort_stats("tottime").print_stats(4)
