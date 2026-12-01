# 10-4 · 시간이 새는 곳 찾기 — cProfile 프로파일러 · 측정표 완성 · 왜 NumPy일까 · 1부 마무리

「파이썬부터 LLM까지」 10-4편 코드예요. 10단원과 1부의 마지막 편이에요.

```bash
cd 10-4
uv run ins_time.py         # 10-3 과제 답 insertion_sort — 섞인 리스트 vs 이미 정렬된 리스트
uv run profile_mm.py       # 크기 200 행렬 곱(M @ M)을 cProfile로 — 혼자 쓴 시간(tottime)이 긴 순서로 다섯 줄
uv run profile_sort.py     # 크기 4000 merge_sort를 cProfile로
uv run fast_time.py        # M @ M vs matmul_fast (n = 100 · 200) · 1초에 곱셈 몇 번
uv run pytest -q           # test_insertion.py 2개 + test_fast.py 3개
```

- `insertion.py` — 10-3 과제 답 `insertion_sort` (한 장씩 집어서 앞쪽의 알맞은 자리에 끼우기 · O(n²), 이미 정렬된 리스트면 O(n))
- `profile_mm.py` · `profile_sort.py` — `cProfile.Profile()`을 `with`로 감싸서 재고, `pstats`로 `tottime` 순서대로 보기
- `fast.py` — 프로파일을 보고 고친 `matmul_fast` (열은 한 번만 꺼내고, `Vector`를 새로 만들지 않아요). 1.1~1.2배쯤 빨라지고, 남은 시간은 곱하고 더하는 계산 자체예요.
- `vector.py` · `matrix.py` · `square.py` — 10-1과 같아요 · `merge.py` — 10-3과 같아요 · `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

걸린 시간은 컴퓨터와 그때의 상태에 따라 달라요. 프로파일러를 켜면 재는 일 자체 때문에 조금 느려져요.
