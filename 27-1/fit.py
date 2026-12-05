from em import em
from stay import x

w, m, s = em(x, m=[20, 30], s=[10, 10], show=True)   # 일부러 엉성한 첫 추측
print("비율:", w.round(2), "· 평균:", m.round(1), "· 표준편차:", s.round(1))
