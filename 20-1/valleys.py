from diff import central
from gd import descend


def hills(x):                                    # 골짜기가 두 개인 길
    return x**4 - 4 * x**2 + x


def slope(x):
    return central(hills, x)                     # 손 계산 대신 중심 차분 (15-2)


if __name__ == "__main__":
    for start in (-0.5, 0.5):
        x = descend(slope, start, 0.02, 200)[-1]
        print(f"출발 {start:>4}  →  x = {x:.4f}  높이 {hills(x):.4f}")
