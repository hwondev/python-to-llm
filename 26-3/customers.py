import numpy as np

rng = np.random.default_rng(7)
kinds = np.array([[12, 4], [3.5, 15], [6, 9]])  # 만들 때만 쓰는 세 종류 (k-means는 몰라요)
X = np.vstack([k + rng.normal(0, 1.2, (10, 2)) for k in kinds]).round(1)
# X: 손님 30명 · [한 달 평균 방문 횟수, 한 번에 쓰는 돈(천 원)]
