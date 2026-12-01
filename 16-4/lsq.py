import numpy as np

from formulas import grad_lsq

A = np.array([[1.0, 1.0], [1.0, 2.0], [1.0, 3.0]])   # 13-4의 [1 | t]
y = np.array([1.0, 2.0, 2.0])

if __name__ == "__main__":
    best = np.linalg.solve(A.T @ A, A.T @ y)     # 정규방정식 · 13-4
    print("최소제곱 답 (C, D) =", np.round(best, 4))
    print("그 점의 그래디언트가 0인가 =", np.allclose(grad_lsq(A, y, best), 0))
    print("(0, 1)의 그래디언트 =", grad_lsq(A, y, np.array([0.0, 1.0])))
