# 06-2 · 직접 에러 일으키기 — raise
def average(nums):
    """nums의 평균을 돌려줘요. 빈 리스트면 ValueError"""
    if len(nums) == 0:
        raise ValueError("빈 리스트는 평균을 낼 수 없어요")
    return sum(nums) / len(nums)
