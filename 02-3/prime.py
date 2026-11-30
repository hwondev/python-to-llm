# 02-3 · 소수 판별 — for · break · else
n = int(input("2 이상의 정수: "))
for d in range(2, n):
    if n % d == 0:
        print(f"{n} = {d} × {n // d} → 소수가 아니에요")
        break
else:
    print(f"{n} → 소수예요")
