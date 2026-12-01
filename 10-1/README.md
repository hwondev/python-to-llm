# 10-1 · 두 배 크면 일곱 배 느려요 — perf_counter · timeit으로 행렬 곱 시간 재기 · 10단원 시작

「파이썬부터 LLM까지」 10-1편 코드예요.

```bash
cd 10-1
uv run stopwatch.py        # 같은 계산을 perf_counter로 다섯 번 재기 — 잴 때마다 조금씩 달라요
uv run best.py             # timeit.repeat으로 다섯 번 재서 가장 빠른 값 고르기
uv run python -m timeit "sum(range(1000))"   # 터미널에서 바로 재기
uv run matmul_time.py      # 행렬 곱 M @ M을 n = 25 · 50 · 100 · 200으로 재기 — 두 배면 7배쯤
uv run pytest -q           # test_identity.py 2개(09-4 과제 답) + test_square.py 1개
```

- `matrix.py` — 09-4의 Matrix + 과제 답 `identity(n)` (대각선만 1인 단위 행렬)
- `stopwatch.py` — 잴 계산 `work()`와 `__name__` 가드 아래의 다섯 번 재기
- `best.py` — `timeit.repeat(work, number=1, repeat=5)`와 `min`
- `square.py` — 크기를 마음대로 바꾸는 n × n 행렬 `square(n)`
- `matmul_time.py` — 크기를 두 배씩 키우며 시간과 몇 배인지 찍기
- `vector.py` — 09-4와 같아요 · `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

걸린 시간은 컴퓨터와 그때의 상태에 따라 달라요. 다른 무거운 프로그램을 끄고 재 보세요.
