import timeit
import numpy as np

n = 12
H = np.array([[1 / (i + j + 1) for j in range(n)] for i in range(n)])   # 까다로운 행렬
b = H @ np.ones(n)                               # 정답은 1이 열두 개
for name, x in [("inv @ b", np.linalg.inv(H) @ b), ("solve  ", np.linalg.solve(H, b))]:
    print(f"{name}   A @ x와 b의 차이 {np.abs(H @ x - b).max():.1e}")

n = 500
rng = np.random.default_rng(0)
A = rng.random((n, n))
b = rng.random(n)
t_inv = min(timeit.repeat(lambda: np.linalg.inv(A) @ b, number=10, repeat=5)) / 10
t_sol = min(timeit.repeat(lambda: np.linalg.solve(A, b), number=10, repeat=5)) / 10
print(f"n={n}   inv @ b {t_inv * 1000:.2f}밀리초   solve {t_sol * 1000:.2f}밀리초")
