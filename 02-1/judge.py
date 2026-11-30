# 02-1 · 한 번 맞히기 — 정답은 37
secret = 37
guess = int(input("숫자를 맞혀 보세요: "))

if guess == secret:
    print("맞았어요!")
elif guess < secret:
    print("더 큰 숫자예요.")
else:
    print("더 작은 숫자예요.")
