import numpy as np


def roc_points(p, y):                            # 기준을 확률값마다 내리며 (FPR, TPR)
    pts = [(0.0, 0.0)]                           # 기준이 아주 높으면 아무도 안 불러요
    for th in np.sort(np.unique(p))[::-1]:
        h = p >= th
        tpr = np.sum(h & (y == 1)) / np.sum(y == 1)   # 재현율 — 바쁜 날 중 부른 날
        fpr = np.sum(h & (y == 0)) / np.sum(y == 0)   # 한가한 날 중 괜히 부른 날
        pts.append((fpr, tpr))
    return np.array(pts)


def auc(pts):                                    # 곡선 아래 넓이 — 사다리꼴로 더해요
    return np.trapezoid(pts[:, 1], pts[:, 0])


def pair_auc(p, y):                              # 바쁜 날 · 한가한 날을 한 쌍씩 견주기
    pos, neg = p[y == 1], p[y == 0]
    win = pos[:, None] > neg[None, :]            # 바쁜 날 확률이 더 높은 쌍
    tie = pos[:, None] == neg[None, :]           # 같으면 반만 쳐요
    return np.mean(win) + 0.5 * np.mean(tie)
