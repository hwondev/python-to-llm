import itertools
import time
import timeit
import numpy as np

rng = np.random.default_rng(0)
for n in range(1, 7):                            # 미지수 개수
    while True:
        A = rng.integers(-3, 4, size=(n, n))
        if round(np.linalg.det(A)) != 0:         # 답이 딱 하나인 A만
            break
    x_true = rng.integers(-5, 6, size=n)
    b = A @ x_true

    t = time.perf_counter()
    found = [x for x in itertools.product(range(-5, 6), repeat=n)
             if np.array_equal(A @ x, b)]
    slow = time.perf_counter() - t
    assert found == [tuple(x_true)]              # 찾은 답은 딱 하나
    fast = min(timeit.repeat(lambda: np.linalg.solve(A, b), number=100, repeat=5)) / 100
    print(f"n={n}  넣어 본 수 {11 ** n:>9,}번  {slow:7.4f}초   solve {fast * 1e6:4.0f}마이크로초")
