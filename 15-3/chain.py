import math

from diff import central


def wave(x):
    return math.sin(x**2)                        # 안쪽 x², 바깥 sin


def dwave(x):
    return math.cos(x**2) * 2 * x                # 바깥의 기울기 × 안쪽의 기울기


for x in (0.5, 1.0, 1.5, 2.0):
    print(f"x = {x}   공식 {dwave(x):9.6f}   central {central(wave, x):9.6f}")
