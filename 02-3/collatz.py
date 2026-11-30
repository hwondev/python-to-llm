# 02-3 · 02-2 과제 답 ② — 콜라츠
n = int(input("시작 숫자: "))
steps = 0
top = n
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    steps += 1
    if n > top:
        top = n
print(f"{steps}번 만에 1 · 가장 컸던 수 {top}")
