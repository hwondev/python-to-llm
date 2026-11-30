# 02-2 · 02-1 과제 답 — 윤년 판별기
year = int(input("연도를 넣어 주세요: "))

if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print(f"{year}년 → 윤년이에요")
else:
    print(f"{year}년 → 평년이에요")
