# 07-2 · 리스트와 딕셔너리, 찾는 속도 재기
import time

N = 1_000_000
nums = list(range(N))          # 0부터 999,999까지
lookup = {}
for x in nums:
    lookup[x] = True           # 같은 수를 키로 둔 딕셔너리

start = time.perf_counter()
for i in range(100):
    found = (N - 1) in nums    # 리스트 — 앞에서부터 하나씩
list_time = time.perf_counter() - start

start = time.perf_counter()
for i in range(100):
    found = (N - 1) in lookup  # 딕셔너리 — 해시로 바로
dict_time = time.perf_counter() - start

print(f"리스트   {list_time:.4f}초")
print(f"딕셔너리 {dict_time:.6f}초")
print(f"약 {list_time / dict_time:,.0f}배")
