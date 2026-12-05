import numpy as np

rng = np.random.default_rng(9)
quick = rng.normal(10, 3, 14)                    # 만들 때만 쓰는 두 종류: 잠깐 들르는 손님
sit = rng.normal(40, 10, 16)                     # 자리에 앉아 머무는 손님
x = np.concatenate([quick, sit]).round()
# x: 카페 손님 30명이 머문 시간(분) · 정답 칸 없음
