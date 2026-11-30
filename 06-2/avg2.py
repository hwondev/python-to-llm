# 06-2 · 에러는 부른 쪽으로 올라가요 — 부른 쪽에서 받아 내기
def average(nums):
    return sum(nums) / len(nums)


def report(name, scores):
    try:
        print(name, "평균", average(scores))
    except ZeroDivisionError:
        print(name, "아직 점수 없음")


report("서준", [90, 80, 70])
report("하은", [])
report("도윤", [100])
