# 02-2 · 맞힐 때까지 — 정답은 아직 37
secret = 37
count = 0

while True:
    text = input("숫자를 맞혀 보세요: ")
    if not text.isdigit():
        print("숫자로 넣어 주세요.")
        continue
    guess = int(text)
    count += 1
    if guess == secret:
        print(f"맞았어요! {count}번 만에 맞혔어요.")
        break
    elif guess < secret:
        print("더 큰 숫자예요.")
    else:
        print("더 작은 숫자예요.")
