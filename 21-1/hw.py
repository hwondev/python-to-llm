import numpy as np

from adam import adam
from beta import steps_to_bottom
from bowl2 import grad

p0 = np.array([10.0, 1.0])
tilted = np.array([[11.0, 9.0], [9.0, 11.0]])   # 20-2의 기울어진 그릇


def tilted_grad(p):                              # 기울기 = tilted @ p
    return tilted @ p


if __name__ == "__main__":
    for lr in (0.1, 0.3, 1.0):
        n = steps_to_bottom(adam(grad, p0, lr, 5000))
        print(f"① 학습률 {lr:<3}  {n:>3}걸음")
    n = steps_to_bottom(adam(tilted_grad, p0, 0.3, 5000))
    print(f"② 기울어진 그릇  학습률 0.3  {n}걸음")
