import numpy as np
from flip import flip, crop

img = np.array([[0, 100, 200],
                [50, 150, 250]], dtype=np.uint8)  # 11-3의 작은 사진
f = flip(img)
print(f)                                         # 좌우로 뒤집혔어요
print(np.shares_memory(img, f), f.strides)       # 뷰 · 보폭 (3, -1)
c = crop(img, 0, 1, 2, 2)                        # 위 0, 왼쪽 1, 높이 2, 너비 2
c[:] = 0
print(img)                                       # 원래 사진은 그대로
