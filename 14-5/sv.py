import numpy as np
from hw import rank_for
from picture import draw

img = draw()
noise = np.random.default_rng(0).random(img.shape)      # 같은 크기의 무작위 점들
for name, A in (("그림", img), ("무작위", noise)):
    s = np.linalg.svd(A, compute_uv=False)
    print(name, "특잇값 앞 6개", s[:6].round(1))
    k = [rank_for(A, r) for r in (0.9, 0.99, 0.999)]     # 90% · 99% · 99.9%
    print(name, "  랭크", np.linalg.matrix_rank(A), "  90% · 99% · 99.9% →", k)
