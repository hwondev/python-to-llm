import math

from diff import forward


def central(f, x, h=1e-5):                       # 15-1 과제 답 — 앞뒤로 한 걸음씩
    return (f(x + h) - f(x - h)) / (2 * h)


def cube(x):
    return x**3


if __name__ == "__main__":
    print(f"x³ · x = 2 · h = 0.1   forward 차이 {forward(cube, 2.0, 0.1) - 12:.6f}   central 차이 {central(cube, 2.0, 0.1) - 12:.6f}")
    print(f"sin · x = 0.5   central {central(math.sin, 0.5):.10f}   cos {math.cos(0.5):.10f}")
