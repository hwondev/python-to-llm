import numpy as np
from lu import lu_solve


def lu_solve_many(L, U, B):                      # 12-4 과제 답 — B의 열마다 풀기
    answers = [lu_solve(L, U, B[:, j]) for j in range(B.shape[1])]
    return np.column_stack(answers)              # 답들을 다시 열로 모으기
