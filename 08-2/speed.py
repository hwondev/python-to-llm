import time
import fib
import fib_memo

start = time.perf_counter()
fib.fib(30)
slow = time.perf_counter() - start

start = time.perf_counter()
fib_memo.fib(30)
fast = time.perf_counter() - start

print(f"그냥 재귀  {slow:.4f}초 · {sum(fib.count.values()):,}번 불림")
print(f"메모       {fast:.6f}초 · {len(fib_memo.memo)}개 기억")
print(f"약 {slow / fast:,.0f}배")
