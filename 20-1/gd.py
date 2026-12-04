def bowl(x):                                     # 바닥이 x = 3인 그릇
    return (x - 3) ** 2


def slope(x):                                    # 손으로 구한 기울기 (15단원)
    return 2 * (x - 3)


def descend(slope, x, lr, steps):                # 경사 하강 — 기울기 반대쪽으로 lr만큼씩
    path = [x]
    for _ in range(steps):
        x = x - lr * slope(x)
        path.append(x)
    return path


if __name__ == "__main__":
    path = descend(slope, 0.0, 0.1, 50)
    for step in (0, 1, 2, 3, 5, 10, 20, 50):
        x = path[step]
        print(f"{step:>2}걸음  x = {x:.4f}  손실 {bowl(x):.4f}  바닥까지 {3 - x:.4f}")
