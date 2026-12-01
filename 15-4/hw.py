import math

from diff import central


def root(x):                                     # 15-3 과제 답 — 바깥 제곱근 · 안쪽 1 + x²
    return math.sqrt(1 + x**2)


def droot(x):                                    # 1 / (2√u) × 2x = x / √(1 + x²)
    return x / math.sqrt(1 + x**2)


if __name__ == "__main__":
    for x in (-2.0, 0.0, 1.0, 3.0):
        print(f"x = {x:4}   공식 {droot(x):9.6f}   central {central(root, x):9.6f}")
