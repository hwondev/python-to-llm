# 03-3 · 이분 탐색으로 제곱근 찾기 — 반씩 좁히기
x = float(input("숫자: "))
epsilon = 0.01
low = 0.0
high = max(1.0, x)
guess = (low + high) / 2
count = 1
while abs(guess ** 2 - x) >= epsilon:
    print(count, low, high, guess)
    if guess ** 2 < x:
        low = guess
    else:
        high = guess
    guess = (low + high) / 2
    count = count + 1
print(f"추측 {count}번")
print(f"{x}의 제곱근 ≈ {guess}")
