import numpy as np
from gs import qr, lstsq_qr

t = np.array([1, 2, 3])                          # 13-4의 점 세 개
y = np.array([1, 2, 2])
A = np.column_stack([np.ones_like(t), t])

Q, R = qr(A)
print("Q =", Q.round(4).tolist())
print("Q.T @ Q =", (Q.T @ Q).round(4).tolist())
print("R =", R.round(4).tolist())
print("Q @ R == A", np.allclose(Q @ R, A))
print("그림자 Q @ (Q.T @ y) =", (Q @ (Q.T @ y)).round(4))
print("C, D =", lstsq_qr(A, y).round(4))
