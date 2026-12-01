def has_dup_sorted(nums):                        # 정렬하면 같은 값끼리 붙어요
    s = sorted(nums)
    for i in range(len(s) - 1):
        if s[i] == s[i + 1]:                     # 이웃끼리만 견줘요
            return True
    return False
