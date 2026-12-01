import numpy as np

F = np.array([[1, 1], [1, 0]])                   # (다음, 지금) = F @ (지금, 이전)
lam, Q = np.linalg.eigh(F)                       # F는 대칭 행렬
print("고유값", lam.round(6))
for n in (10, 30, 50):
    exact = np.linalg.matrix_power(F, n)[0, 1]   # 피보나치 n번째 수
    approx = lam[-1] ** n / np.sqrt(5)           # 큰 고유값의 n제곱 / √5
    print(f"n = {n}   {exact}   {approx:.3f}")
