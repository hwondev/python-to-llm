import numpy as np
from elim import solve_by_hand
from naive import naive_solve

np.seterr(all="ignore")                          # 0으로 나누기 경고는 숨겨요
for name, A in [("피벗 0", [[0, 1], [1, 1]]), ("피벗 1e-17", [[1e-17, 1], [1, 1]])]:
    b = [1, 2]
    print(name)
    print("  줄 안 바꿈 ", naive_solve(A, b))
    print("  줄 바꿈   ", solve_by_hand(A, b))
    print("  solve     ", np.linalg.solve(A, b))
