import numpy as np

from bowl2 import descend, grad

for lr in (0.05, 0.09, 0.1, 0.11):
    x, y = descend(grad, np.array([10.0, 1.0]), lr, 30)[-1]
    print(f"학습률 {lr:<4}  x 비율 {1 - lr * 2:5.2f}  y 비율 {1 - lr * 20:5.2f}  30걸음 x = {x:.4f}  y = {y:.4f}")
