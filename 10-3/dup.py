def has_dup_slow(nums):                          # 모든 짝을 하나씩 비교해요
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] == nums[j]:
                return True
    return False


def has_dup_fast(nums):                          # 본 값을 딕셔너리에 적어 둬요
    seen = {}
    for x in nums:
        if x in seen:
            return True
        seen[x] = True
    return False
