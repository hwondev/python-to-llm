import numpy as np

A = np.random.default_rng(0).integers(0, 10, size=(5, 4)).astype(float)
U, s, Vt = np.linalg.svd(A, full_matrices=False)
print("특잇값", s.round(3))
for k in range(1, 5):
    Ak = U[:, :k] @ np.diag(s[:k]) @ Vt[:k]      # 조각 k개만 더하기
    err = np.linalg.norm(A - Ak, 2)              # 남은 차이를 가장 크게 늘이는 양
    print(f"조각 {k}개   남은 차이 {err:.3f}")
