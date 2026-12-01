import numpy as np
from proj import project_line

a = np.array([2, 1])
b = np.array([1, 3])
p = project_line(a, b)                           # b의 그림자
e = b - p                                        # 남은 차이
print("p =", p, "  e =", e, "  e · a =", e @ a)
for c in (0, 0.5, 1, 1.5, 2):                    # 직선 위의 다른 점 c × a까지
    print(f"c = {c}   b까지 거리 {np.linalg.norm(b - c * a):.3f}")
