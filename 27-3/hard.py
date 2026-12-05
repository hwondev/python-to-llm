import numpy as np

from kmeans import kmeans
from stay import x

C, lab = kmeans(x[:, None], 2)                   # 한 칸짜리 표로 바꿔 k-means
print("중심:", C.ravel().round(1), "· 무리 크기:", np.bincount(lab).tolist())
for v in (14, 18, 25):
    i = list(x).index(v)
    print(f"{v}분 손님 → 무리 {'ab'[lab[i]]}")
