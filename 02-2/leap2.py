# 02-2 · 과제 답 — 좁은 조건부터 if · elif
year = int(input("연도를 넣어 주세요: "))

if year % 400 == 0:
    print(f"{year}년 → 윤년이에요")
elif year % 100 == 0:
    print(f"{year}년 → 평년이에요")
elif year % 4 == 0:
    print(f"{year}년 → 윤년이에요")
else:
    print(f"{year}년 → 평년이에요")
