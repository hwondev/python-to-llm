import numpy as np

rng = np.random.default_rng(7)
kinds = np.array([[4, 4], [4, 14], [13, 4], [13, 14]])  # 만들 때만 쓰는 네 종류
X2 = np.vstack([k + rng.normal(0, 1.2, (8, 2)) for k in kinds]).round(1)
# X2: 둘째 가게 손님 32명 · [한 달 평균 방문 횟수, 한 번에 쓰는 돈(천 원)]
