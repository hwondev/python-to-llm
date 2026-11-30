# 04-2 · 04-1 과제 답 — 윤년 판별을 함수로
def is_leap(year):
    """year가 윤년이면 True, 아니면 False"""
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0


for year in range(2000, 2031):
    if is_leap(year):
        print(year)
