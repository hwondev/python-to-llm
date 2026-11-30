# 03단원 결과물 · 제곱근 계산기 — 이분법 vs 뉴턴법 vs math.sqrt
import math

x = float(input("숫자를 넣어 주세요: "))
while x < 0:
    x = float(input("0 이상으로 넣어 주세요: "))
epsilon = 1e-12

# 이분법 — 반씩 좁히기
low = 0.0
high = max(1.0, x)
for b_count in range(1, 101):
    b_guess = (low + high) / 2
    if abs(b_guess ** 2 - x) < epsilon:
        break
    if b_guess ** 2 < x:
        low = b_guess
    else:
        high = b_guess

# 뉴턴법 — 접선 따라가기
n_guess = max(1.0, x)
for n_count in range(1, 101):
    n_guess = n_guess - (n_guess ** 2 - x) / (2 * n_guess)
    if abs(n_guess ** 2 - x) < epsilon:
        break

print(f"이분법    {b_guess} ({b_count}번)")
print(f"뉴턴법    {n_guess} ({n_count}번)")
print(f"math.sqrt {math.sqrt(x)}")
