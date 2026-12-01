import numpy as np
from brighten import brighten

img = np.array([[0, 100, 200],
                [50, 150, 250]], dtype=np.uint8)  # 두 줄 세 칸짜리 작은 사진
print(img + 100)                                 # 그냥 더하면 넘쳐요
print(brighten(img, 100))                        # 255에서 멈춰요
