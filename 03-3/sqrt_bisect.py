# 03-3 · 이분 탐색 제곱근 — 오차를 고르고, 최대 100번까지만
x = float(input("숫자: "))
epsilon = float(input("오차: "))
low = 0.0
high = max(1.0, x)
for count in range(1, 101):
    guess = (low + high) / 2
    if abs(guess ** 2 - x) < epsilon:
        print(f"{count}번 만에 {guess}")
        break
    if guess ** 2 < x:
        low = guess
    else:
        high = guess
else:
    print(f"100번 안에 못 찾았어요. 마지막 추측 {guess}")
