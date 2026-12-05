import numpy as np

from customers import X
from kmeans import assign, cost, kmeans

for k in (2, 4):                                 # ① k를 2와 4로
    C, lab = kmeans(X, k)
    print(f"① k = {k} · 비용 {cost(X, C, lab):.1f} · 무리 크기 {np.bincount(lab).tolist()}")

C, lab = kmeans(X, 3)                            # ② 새 손님 두 명 붙이기
new = np.array([[8, 6], [4, 12]])
print("② 새 손님", new.tolist(), "→", ["abc"[j] for j in assign(new, C)])
