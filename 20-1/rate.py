from gd import descend, slope

for lr in (0.01, 0.1, 0.5, 0.9, 1.0, 1.1):
    path = descend(slope, 0.0, lr, 20)
    first = "  ".join(f"{x:.2f}" for x in path[1:4])
    print(f"학습률 {lr:<4}  1~3걸음 {first:<20}  20걸음 x = {path[20]:.4f}")
