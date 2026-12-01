import os

import numpy as np
from picture import draw
from png import save_png

img = draw()
h, w = img.shape
U, s, Vt = np.linalg.svd(img, full_matrices=False)
os.makedirs("out", exist_ok=True)
save_png("out/original.png", img)
print(f"그림 {h} × {w} = 숫자 {h * w}개")
for k in (1, 5, 10, 20, 40):
    Ak = U[:, :k] @ np.diag(s[:k]) @ Vt[:k]      # 조각 k개만 더한 그림
    save_png(f"out/k{k}.png", Ak)
    err = np.linalg.norm(img - Ak) / np.linalg.norm(img)   # 남은 차이 · 원래 그림에 대한 비율
    keep = k * (h + w + 1) / (h * w)             # 남길 숫자 · 원래에 대한 비율
    print(f"k = {k:>2}   숫자 {keep:6.1%}   차이 {err:6.2%}")
