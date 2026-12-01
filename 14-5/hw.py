import numpy as np


def rank_for(A, ratio=0.9):                      # 14-4 과제 답 — 조각을 몇 개 남길까
    s = np.linalg.svd(A, compute_uv=False)
    share = np.cumsum(s**2) / (s**2).sum()       # 앞에서부터 쌓은 비율
    return int(np.argmax(share >= ratio)) + 1    # 처음으로 ratio 이상이 되는 자리 + 1


if __name__ == "__main__":
    A = np.diag([3, 2, 1])
    s = np.linalg.svd(A, compute_uv=False)
    print("쌓은 비율", (np.cumsum(s**2) / (s**2).sum()).round(3))
    for r in (0.5, 0.9, 0.95):
        print(f"ratio {r}  →  조각 {rank_for(A, r)}개")
