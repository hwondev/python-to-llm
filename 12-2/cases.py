import numpy as np

systems = [
    ("하나", [[1, 2], [3, 1]], [4, 5]),          # 두 직선이 한 점에서 만나요
    ("없음", [[1, 2], [2, 4]], [5, 6]),          # 나란한 두 직선
    ("끝없이", [[1, 2], [2, 4]], [5, 10]),       # 같은 직선 두 번
]
for name, A, b in systems:
    try:
        x = np.linalg.solve(np.array(A), np.array(b))
        print(f"{name:　<3}  x = {x}")
    except np.linalg.LinAlgError as e:
        print(f"{name:　<3}  LinAlgError: {e}")
