import timeit
import numpy as np

nums = list(range(1_000_000))
a = np.arange(1_000_000)


def best(f, number=100):                         # 다섯 번 재서 가장 빠른 값 (한 번 평균)
    return min(timeit.repeat(f, number=number, repeat=5)) / number


t1 = best(lambda: nums[:500_000])                # 리스트 자르기 — 칸 오십만 개를 복사
t2 = best(lambda: a[:500_000])                   # 배열 자르기 — 뷰만 만들어요
t3 = best(lambda: a[:500_000].copy())            # 배열 자르기 + 복사
print(f"리스트 자르기     {t1 * 1e6:9.2f}마이크로초")
print(f"배열 자르기(뷰)   {t2 * 1e6:9.2f}마이크로초")
print(f"배열 자르기+copy  {t3 * 1e6:9.2f}마이크로초")
