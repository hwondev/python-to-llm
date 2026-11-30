# 05-2 · 리스트는 자리를 넉넉히 잡아 둬요 — sys.getsizeof로 재기
import sys

a = []
last = sys.getsizeof(a)
print(f"길이 0 → {last}바이트")
for i in range(1, 41):
    a.append(i)
    size = sys.getsizeof(a)
    if size != last:
        print(f"길이 {len(a)} → {size}바이트")
        last = size
