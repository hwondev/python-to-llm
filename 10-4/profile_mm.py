import cProfile
import pstats
from square import square

M = square(200)
with cProfile.Profile() as pr:                   # 이 안에서 불린 함수를 모두 기록해요
    M @ M
pstats.Stats(pr).sort_stats("tottime").print_stats(5)   # 혼자 쓴 시간이 긴 순서로 다섯 줄
