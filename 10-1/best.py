import timeit
from stopwatch import work

times = timeit.repeat(work, number=1, repeat=5)  # 한 번씩, 다섯 번 재기
print([round(t, 4) for t in times])
print(f"가장 빠른 값 {min(times):.4f}초")
