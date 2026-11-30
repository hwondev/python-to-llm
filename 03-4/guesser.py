# 03-4 · 03-3 과제 답 — 컴퓨터가 내 숫자 맞히기 (이분 탐색)
print("1부터 1000 사이의 숫자를 하나 생각하세요.")
low = 1
high = 1000
for turn in range(1, 11):
    guess = (low + high) // 2
    answer = input(f"{turn}번째 추측 {guess} — 내 숫자가 (크다/작다/맞다): ")
    if answer == "맞다":
        print(f"{turn}번 만에 맞혔어요!")
        break
    elif answer == "크다":
        low = guess + 1
    else:
        high = guess - 1
else:
    print("어딘가 대답이 엇갈린 것 같아요.")
