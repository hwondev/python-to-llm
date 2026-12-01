import numpy as np


def sing_values(A):                              # 14-3 과제 답 — A.T @ A의 고유값으로 특잇값 구하기
    A = np.asarray(A, float)
    lam = np.linalg.eigvalsh(A.T @ A)            # 대칭 행렬 → 실수 고유값 (작은 것부터)
    return np.sqrt(np.clip(lam, 0, None))[::-1]  # 작은 음수는 0으로 · 제곱근 · 큰 것부터


if __name__ == "__main__":
    A = np.array([[1, 1], [1, 2], [1, 3]])       # 13-4의 점 세 개 행렬
    print("sing_values   ", sing_values(A).round(6))
    print("np.linalg.svd ", np.linalg.svd(A, compute_uv=False).round(6))
