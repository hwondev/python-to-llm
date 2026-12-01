import timeit
import numpy as np
from faces import by_cells, by_columns, by_rows, by_outers

n = 200
rng = np.random.default_rng(0)
A = rng.random((n, n))
B = rng.random((n, n))


def best(f, number):
    return min(timeit.repeat(f, number=number, repeat=5)) / number


ways = [("① 칸마다", by_cells, n * n, 1), ("② 열마다", by_columns, n, 10),
        ("③ 줄마다", by_rows, n, 10), ("④ 바깥곱", by_outers, n, 10),
        ("A @ B", lambda A, B: A @ B, 1, 100)]
for name, f, asks, k in ways:
    t = best(lambda: f(A, B), k)
    print(f"{t * 1000:8.3f}밀리초   부탁 {asks:6,}번   {name}")
