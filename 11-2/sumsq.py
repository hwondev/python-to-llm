def sum_sq_list(nums):                           # 11-1 과제 답 — 리스트 버전
    return sum([x * x for x in nums])            # 칸마다 제곱해서 모두 더하기


def sum_sq_array(a):                             # 배열 버전 — 반복문이 없어요
    return (a * a).sum()                         # 칸마다 곱한 배열을 넘파이의 sum으로
