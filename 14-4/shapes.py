import numpy as np

A = np.array([[1, 1], [1, 2], [1, 3]])           # 13-4의 점 세 개 — 3줄 2칸
U, s, Vt = np.linalg.svd(A)
print("전부     U", U.shape, "  s", s.shape, "  Vt", Vt.shape)
Uh, s, Vt = np.linalg.svd(A, full_matrices=False)
print("줄인 것  U", Uh.shape, "  s", s.shape, "  Vt", Vt.shape)
print("특잇값", s.round(4))
print("Uh @ diag(s) @ Vt == A", np.allclose(Uh @ np.diag(s) @ Vt, A))
u3 = U[:, 2]                                     # 전부 받을 때만 있는 U의 마지막 열
print("U의 마지막 열", u3.round(4), "  A.T @ 그 열", (A.T @ u3).round(10) + 0)
