def merge(left, right):                          # 10-4 과제 답 — len은 반복 전에 한 번만
    out = []
    i, j = 0, 0
    n, m = len(left), len(right)                 # 반복하는 동안 길이는 그대로예요
    while i < n and j < m:
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    return out + left[i:] + right[j:]


def merge_sort(nums):
    if len(nums) <= 1:
        return list(nums)
    mid = len(nums) // 2
    return merge(merge_sort(nums[:mid]), merge_sort(nums[mid:]))
