import numpy as np

from beta import steps_to_bottom
from bowl2 import grad
from momentum import heavy_ball

if __name__ == "__main__":
    p0 = np.array([10.0, 1.0])
    for beta in (0.4, 0.5, 0.6):
        print(f"① beta {beta}  바닥 0.001 안까지 {steps_to_bottom(heavy_ball(grad, p0, 0.09, beta, 3000))}걸음")
    x, y = heavy_ball(grad, p0, 0.11, 0.5, 30)[-1]
    print(f"② 학습률 0.11 · beta 0.5  30걸음 ({x:.5f}, {y:.5f})")
