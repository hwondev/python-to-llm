import numpy as np

A = np.array([[3, 0], [4, 5]])
U, s, Vt = np.linalg.svd(A)                      # A = U @ diag(s) @ Vt
print("특잇값", s.round(4))
print("U  =", U.round(4).tolist())
print("Vt =", Vt.round(4).tolist())
print("U @ diag(s) @ Vt == A", np.allclose(U @ np.diag(s) @ Vt, A))
print("U.T @ U == I", np.allclose(U.T @ U, np.eye(2)))
print("Vt @ Vt.T == I", np.allclose(Vt @ Vt.T, np.eye(2)))
for i in range(2):
    v, u = Vt[i], U[:, i]                        # Vt의 줄 = V의 열
    print(f"A @ v{i + 1} == {s[i]:.4f} × u{i + 1}", np.allclose(A @ v, s[i] * u))
