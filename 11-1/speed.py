import timeit
import numpy as np

nums = list(range(1_000_000))                    # 백만 개
a = np.array(nums)                               # 같은 숫자를 배열로


def best(f, number=1):                           # 다섯 번 재서 가장 빠른 값 (한 번 평균)
    return min(timeit.repeat(f, number=number, repeat=5)) / number


t1 = best(lambda: [x + 1 for x in nums])
t2 = best(lambda: a + 1)
print(f"모두 1 더하기   리스트 {t1:.4f}초   배열 {t2:.5f}초   {t1 / t2:.0f}배")
t1 = best(lambda: sum(nums))
t2 = best(lambda: a.sum())
print(f"모두 더하기     리스트 {t1:.4f}초   배열 {t2:.5f}초   {t1 / t2:.0f}배")

small = [1, 2, 3]                                # 칸이 세 개뿐일 때
s = np.array(small)
t1 = best(lambda: [x + 1 for x in small], 100_000)   # 너무 빨라서 십만 번씩 재요
t2 = best(lambda: s + 1, 100_000)
print(f"세 개에 1 더하기 리스트 {t1 * 1e9:.0f}나노초   배열 {t2 * 1e9:.0f}나노초")
