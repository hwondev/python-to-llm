# 03-1 · 추측하고 확인하기 — 정수의 세제곱근 찾기
x = int(input("정수를 넣어 주세요: "))
n = abs(x)

for guess in range(n + 1):
    if guess ** 3 >= n:
        break

tries = guess + 1
if guess ** 3 != n:
    print(f"완전 세제곱수가 아니에요. (추측 {tries}번)")
else:
    if x < 0:
        guess = -guess
    print(f"{x}의 세제곱근 = {guess} (추측 {tries}번)")
