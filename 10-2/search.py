def linear_search(nums, target):                 # 앞에서부터 하나씩
    steps = 0
    for i in range(len(nums)):
        steps += 1
        if nums[i] == target:
            return i, steps
    return -1, steps


def binary_search(nums, target):                 # 정렬된 리스트를 반씩 좁혀요
    lo, hi = 0, len(nums) - 1
    steps = 0
    while lo <= hi:
        steps += 1
        mid = (lo + hi) // 2                     # 가운데 칸
        if nums[mid] == target:
            return mid, steps
        if nums[mid] < target:
            lo = mid + 1                         # 오른쪽 반만 남겨요
        else:
            hi = mid - 1                         # 왼쪽 반만 남겨요
    return -1, steps
