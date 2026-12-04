import numpy as np

from bowl2 import H

tilted = np.array([[11.0, 9.0], [9.0, 11.0]])    # 기울어진 그릇 — 굽은 방향이 대각선

if __name__ == "__main__":
    for name, M in (("반듯한 그릇", H), ("기울어진 그릇", tilted)):
        lam, vec = np.linalg.eigh(M)             # 굽은 정도 = 고유값 · 굽은 방향 = 고유벡터 (14-1)
        print(f"{name}  고유값 {lam}  한계 2 / {lam.max():.0f} = {2 / lam.max():.2f}")
        print(f"   방향 {np.round(vec[:, 0], 4)}  {np.round(vec[:, 1], 4)}")
    best = 2 / (2 + 20)
    print(f"가장 좋은 학습률 2 / (2 + 20) = {best:.4f}  비율 {1 - best * 2:.4f}  {1 - best * 20:.4f}")
