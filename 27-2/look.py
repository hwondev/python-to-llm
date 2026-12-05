import numpy as np

from customers import X


def show(X, lab=None, C=None):                   # 글자 지도: 가로 방문 0~16 · 세로 돈 0~18
    M = np.full((13, 33), " ")
    for i, (v, m) in enumerate(X):
        M[round((18 - m) / 1.5), round(v * 2)] = "*" if lab is None else "abcd"[lab[i]]
    if C is not None:
        for j, (v, m) in enumerate(C):
            M[round((18 - m) / 1.5), round(v * 2)] = "ABCD"[j]
    print("\n".join("|" + "".join(r) for r in M))
    print("+" + "-" * 33)


if __name__ == "__main__":
    show(X)
    print(f"손님 {len(X)}명 · 정답 칸 없음")
