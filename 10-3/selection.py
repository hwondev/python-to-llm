def selection_sort(nums):
    a = list(nums)                               # 원본은 두고 복사본을 정렬해요
    for i in range(len(a)):
        m = i                                    # 남은 칸에서 가장 작은 값의 자리
        for j in range(i + 1, len(a)):
            if a[j] < a[m]:
                m = j
        a[i], a[m] = a[m], a[i]                  # 그 값을 i번 칸으로 보내요
    return a
