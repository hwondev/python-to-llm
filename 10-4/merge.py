def merge(left, right):                          # 정렬된 두 리스트를 하나로
    out = []
    i, j = 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:                  # 두 맨 앞 중 작은 쪽을 꺼내요
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    return out + left[i:] + right[j:]            # 남은 쪽은 그대로 붙여요


def merge_sort(nums):
    if len(nums) <= 1:                           # 바닥 — 이미 정렬돼 있어요
        return list(nums)
    mid = len(nums) // 2
    return merge(merge_sort(nums[:mid]), merge_sort(nums[mid:]))
