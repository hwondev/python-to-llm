# 02-1 · 짝수일까 홀수일까 — 2로 나눈 나머지
n = int(input("정수를 넣어 주세요: "))

if n % 2 == 0:
    print(f"{n} → 짝수예요")
else:
    print(f"{n} → 홀수예요")
print("판단 끝!")
