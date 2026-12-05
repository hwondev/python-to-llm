import numpy as np

from em import e_step, em
from stay import x

w3, m3, s3 = em(x, m=[10, 30, 50], s=[10, 10, 10], show=True)   # ① 무리 셋
print("① 비율:", w3.round(2), "· 평균:", m3.round(1), "· 표준편차:", s3.round(1))
w, m, s = em(x, [20, 30], [10, 10])              # ② 무리 둘로 다 맞춘 값
r = e_step(np.array([16.0, 21.0]), w, m, s)
print("② 16분 →", r[0].round(2), "· 21분 →", r[1].round(2))
