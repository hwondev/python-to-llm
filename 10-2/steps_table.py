from search import linear_search, binary_search

for n in [1_000, 2_000, 4_000, 1_000_000]:
    nums = list(range(n))
    _, a = linear_search(nums, n - 1)            # 맨 끝 값 — 가장 오래 걸려요
    _, b = binary_search(nums, n - 1)
    print(f"n = {n:>9,}   하나씩 {a:>9,}걸음   반씩 {b:>2}걸음")
