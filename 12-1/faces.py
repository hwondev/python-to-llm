import numpy as np


def by_cells(A, B):                              # ① 칸마다 — (A의 줄) · (B의 열) 내적
    return np.array([[A[i] @ B[:, j] for j in range(B.shape[1])]
                     for i in range(A.shape[0])])


def by_columns(A, B):                            # ② 열마다 — A @ (B의 열)
    return np.column_stack([A @ B[:, j] for j in range(B.shape[1])])


def by_rows(A, B):                               # ③ 줄마다 — (A의 줄) @ B
    return np.vstack([A[i] @ B for i in range(A.shape[0])])


def by_outers(A, B):                             # ④ (A의 열) × (B의 줄) 바깥곱을 모두 더하기
    return sum(np.outer(A[:, k], B[k]) for k in range(A.shape[1]))
