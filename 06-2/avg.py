# 06-2 · 에러 메시지는 아래에서부터 — 평균 내기
def average(nums):
    return sum(nums) / len(nums)


def report(name, scores):
    print(name, "평균", average(scores))


report("서준", [90, 80, 70])
report("하은", [])
