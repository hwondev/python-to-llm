# 04-3 · 함수를 넘겨받는 이분법 — 어떤 식이든 0이 되는 곳 찾기
import math


def bisect(f, low, high, epsilon=1e-12):
    """f(low) < 0 < f(high)일 때, f(x)가 0에 충분히 가까운 x를 찾아요."""
    for count in range(1, 101):
        mid = (low + high) / 2
        if abs(f(mid)) < epsilon:
            return mid
        if f(mid) < 0:
            low = mid
        else:
            high = mid
    return mid


print(bisect(lambda g: g ** 2 - 2, 0, 2), math.sqrt(2))
print(bisect(lambda g: g ** 3 - 10, 0, 10), math.cbrt(10))
print(bisect(lambda g: g ** 3 + g - 1, 0, 1))
print(bisect(lambda g: g - math.cos(g), 0, 1))
