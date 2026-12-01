import math

from diff import central


def layers(x):
    a = 3 * x + 1                                # 층 1 · 직선
    b = math.sin(a)                              # 층 2 · 사인
    c = b**2                                     # 층 3 · 제곱
    return a, b, c


x = 0.2
a, b, c = layers(x)
print(f"앞으로   a = {a:.4f}   b = {b:.4f}   c = {c:.4f}")
dc_db = 2 * b                                    # 층 3의 기울기
db_da = math.cos(a)                              # 층 2의 기울기
da_dx = 3                                        # 층 1의 기울기
print(f"뒤로     {dc_db:.4f} × {db_da:.4f} × {da_dx} = {dc_db * db_da * da_dx:.6f}")
print(f"central  {central(lambda t: layers(t)[2], x):.6f}")
