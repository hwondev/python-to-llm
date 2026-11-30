# 04-1 · 제곱근 · 세제곱근을 함수 두 개로 — 같은 코드는 한 번만
import math


def bisect_root(x, power, epsilon):
    """x의 power제곱근을 이분법으로 찾아요. x는 0 이상."""
    low = 0.0
    high = max(1.0, x)
    for count in range(1, 101):
        guess = (low + high) / 2
        if abs(guess ** power - x) < epsilon:
            return guess
        if guess ** power < x:
            low = guess
        else:
            high = guess
    return guess


def newton_root(x, power, epsilon):
    """x의 power제곱근을 뉴턴법으로 찾아요. 기울기는 power × g ** (power - 1)."""
    guess = max(1.0, x)
    for count in range(1, 101):
        guess = guess - (guess ** power - x) / (power * guess ** (power - 1))
        if abs(guess ** power - x) < epsilon:
            return guess
    return guess


x = float(input("숫자를 넣어 주세요: "))
print("제곱근  ", bisect_root(x, 2, 1e-12), newton_root(x, 2, 1e-12), math.sqrt(x))
print("세제곱근", bisect_root(x, 3, 1e-12), newton_root(x, 3, 1e-12), math.cbrt(x))
