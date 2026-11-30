# 03-3 · 조금씩 늘려 가며 제곱근 찾기 — 충분히 가까우면 정답
x = float(input("숫자: "))
epsilon = 0.01
step = 0.0001
guess = 0.0
count = 0
while abs(guess ** 2 - x) >= epsilon and guess <= x:
    guess = guess + step
    count = count + 1
print(f"추측 {count}번")
if abs(guess ** 2 - x) >= epsilon:
    print(f"{x}의 제곱근을 못 찾았어요.")
else:
    print(f"{x}의 제곱근 ≈ {guess}")
