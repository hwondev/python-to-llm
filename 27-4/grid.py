import numpy as np

from kernels import linear
from ksvm import fit, score
from margin import X, Y

XS = np.arange(-3, 3.01, 0.2)                    # 가로 31칸
YS = np.arange(2.8, -2.81, -0.4)                 # 세로 15줄 (위에서 아래로)


def draw(kernel, X, y):
    a, b = fit(kernel(X, X), y)
    gx, gy = np.meshgrid(XS, YS)                 # 격자 15줄 × 31칸
    G = np.column_stack([gx.ravel(), gy.ravel()])
    s = score(kernel(G, X), a, y, b).reshape(gx.shape)
    M = np.where(s >= 1, "#", np.where(s <= -1, ".", " "))   # 길 밖 # 또는 . · 길 안 빈칸
    for (px, py), c in zip(X, y):                # 학습 점 찍기
        M[round((2.8 - py) / 0.4), round((px + 3) / 0.2)] = "@" if c > 0 else "o"
    print("\n".join("".join(r) for r in M))
    return a, s


if __name__ == "__main__":
    a, s = draw(linear, X - 2.5, Y)              # 연습용 점을 가운데로 옮겨서
    print(f"서포트 벡터 {np.sum(a > 1e-9)}개")
