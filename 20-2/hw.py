from curve import steep
from gd import descend, slope

if __name__ == "__main__":
    path = descend(slope, 0.0, 0.1, 40)
    first = next(n for n, x in enumerate(path) if 3 - x < 0.001)
    print(f"① 학습률 0.1  {first - 1}걸음 {3 - path[first - 1]:.5f}  →  {first}걸음 {3 - path[first]:.5f}")
    for lr in (0.2, 0.1):
        xs = "  ".join(f"{x:.1f}" for x in descend(steep(5), 0.0, lr, 4))
        print(f"② k = 5  학습률 {lr}  {xs}")
