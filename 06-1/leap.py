# 06-1 · 테스트할 함수 — 04-2의 윤년 판별 그대로
def is_leap(year):
    """year가 윤년이면 True, 아니면 False"""
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
