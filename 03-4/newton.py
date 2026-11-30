# 03-4 · 뉴턴법으로 제곱근 찾기 — 접선이 x축과 만나는 곳으로
x = float(input("숫자: "))
guess = max(1.0, x)
for count in range(1, 101):
    guess = guess - (guess ** 2 - x) / (2 * guess)
    print(count, guess)
    if abs(guess ** 2 - x) < 1e-12:
        break
