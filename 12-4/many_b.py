import timeit
import numpy as np

n, k = 500, 100                                  # 미지수 500개 · b가 100개
rng = np.random.default_rng(0)
A = rng.random((n, n))
B = rng.random((n, k))                           # b 100개를 열로 모은 행렬


def one_by_one():
    return [np.linalg.solve(A, B[:, j]) for j in range(k)]


loop = min(timeit.repeat(one_by_one, number=1, repeat=5))
once = min(timeit.repeat(lambda: np.linalg.solve(A, B), number=10, repeat=5)) / 10
print(f"b 하나씩 {k}번   {loop * 1000:6.1f}밀리초")
print(f"B 한 번에        {once * 1000:6.1f}밀리초   {loop / once:.0f}배")
