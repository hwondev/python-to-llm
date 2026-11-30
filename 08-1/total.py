def total(nums):
    if nums == []:                      # 빈 리스트 — 합은 0
        return 0
    return nums[0] + total(nums[1:])    # 첫 수 + 나머지의 합


def count_down_list(n):
    if n == 0:
        return []
    return [n] + count_down_list(n - 1)


if __name__ == "__main__":
    print(total([3, 1, 4, 1, 5]))
    print(total([]))
    print(count_down_list(5))
