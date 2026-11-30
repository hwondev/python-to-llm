# 03-1 · 02단원 과제 답 — 숫자 맞히기 1~1000 · 기회 10번
import random

secret = random.randint(1, 1000)
print("1부터 1000 사이의 숫자를 하나 골랐어요. 기회는 10번!")

for turn in range(1, 11):
    text = input(f"{turn}번째: ")
    while not text.isdigit():
        text = input("숫자로 넣어 주세요: ")
    guess = int(text)
    if guess == secret:
        print(f"맞았어요! {turn}번 만에 맞혔어요.")
        break
    elif guess < secret:
        print("더 큰 숫자예요.")
    else:
        print("더 작은 숫자예요.")
else:
    print(f"기회를 다 썼어요. 정답은 {secret}!")
