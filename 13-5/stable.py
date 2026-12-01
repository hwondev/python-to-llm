import numpy as np
from fit import columns
from gs import lstsq_qr

t = np.linspace(0, 1, 30)
A = columns(t, 9)                                # 열 10개 · 9차 곡선
x = np.ones(10)                                  # 참값 — 계수가 모두 1
b = A @ x                                        # 잡음 없는 점 30개

print(f"A의 조건수         {np.linalg.cond(A):.1e}")
print(f"A.T @ A의 조건수   {np.linalg.cond(A.T @ A):.1e}")
answers = [("정규방정식", np.linalg.solve(A.T @ A, A.T @ b)),   # 13-4
           ("우리 QR", lstsq_qr(A, b)),
           ("lstsq", np.linalg.lstsq(A, b)[0])]
for name, z in answers:
    print(f"참값과 가장 큰 차이 {np.abs(z - x).max():.1e}   {name}")
