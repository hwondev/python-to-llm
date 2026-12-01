import numpy as np

A = np.array([[3, 0], [4, 5]])
t = np.linspace(0, 2 * np.pi, 3601)
X = np.stack([np.cos(t), np.sin(t)])             # 길이가 1인 벡터 3601개 — 원
L = np.linalg.norm(A @ X, axis=0)                # A를 곱한 뒤의 길이
s = np.linalg.svd(A, compute_uv=False)
print(f"가장 길게   {L.max():.4f}   특잇값 {s[0]:.4f}")
print(f"가장 짧게   {L.min():.4f}   특잇값 {s[1]:.4f}")
