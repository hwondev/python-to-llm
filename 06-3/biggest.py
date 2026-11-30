# 06-3 · 버그 1 — 가장 큰 수 찾기 (print로 찾기)
def biggest(nums):
    best = nums[0]    # 처음엔 best = 0 → 음수만 있으면 0이 나왔어요
    for x in nums:
        if x > best:
            best = x
    return best


print(biggest([3, 8, 5]))
print(biggest([-3, -8, -5]))
