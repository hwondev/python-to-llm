import numpy as np


def brighten(img, k):                            # 11-2 과제 답 — 넘치지 않게 밝게
    big = img.astype(np.int16) + k               # 더 큰 종류로 바꿔서 더하기 (255를 넘어도 돼요)
    return np.minimum(big, 255).astype(np.uint8) # 255로 맞추고 다시 uint8로
