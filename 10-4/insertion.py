def insertion_sort(nums):
    a = list(nums)                               # 복사본을 정렬해요
    for i in range(1, len(a)):
        x = a[i]                                 # 이번에 집은 카드
        j = i - 1
        while j >= 0 and a[j] > x:               # 더 큰 값은 한 칸씩 뒤로 밀어요
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = x                             # 빈자리에 끼워 넣어요
    return a
