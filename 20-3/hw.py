import numpy as np

from bowl2 import descend, grad
from eig import tilted

if __name__ == "__main__":
    x, y = descend(grad, np.array([10.0, 1.0]), 2 / 22, 30)[-1]
    print(f"① 학습률 2/22  30걸음 x = {x:.4f}  y = {y:.4f}")
    for lr in (0.09, 0.11):
        x, y = descend(lambda p: tilted @ p, np.array([10.0, 1.0]), lr, 30)[-1]
        print(f"② 기울어진 그릇  학습률 {lr:<4}  30걸음 ({x:.4f}, {y:.4f})")
