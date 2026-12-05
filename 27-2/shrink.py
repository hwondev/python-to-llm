import numpy as np

from em import e_step

m = np.array([11.1, 42.7])                       # k-means가 찾은 두 중심
w = np.array([0.5, 0.5])                         # 비율은 똑같이
for s in (10, 5, 2, 1):                          # 두 무리 표준편차를 같게, 점점 작게
    r = e_step(np.array([18.0, 25.0]), w, m, np.array([s, s]))
    print(f"s = {s:2d} · 18분 → {r[0].round(2)} · 25분 → {r[1].round(2)}")
