# 10-3 · 같은 정렬, 다른 빅오 — 선택 정렬 O(n²) · 병합 정렬 O(n log n) · sorted는 왜 빠를까

「파이썬부터 LLM까지」 10-3편 코드예요.

```bash
cd 10-3
uv run sort_time.py        # 선택 정렬 · 병합 정렬 · sorted를 n = 1000 · 2000 · 4000으로 재기
uv run pytest -q           # test_dup_sorted.py 2개(10-2 과제 답) + test_sort.py 3개
```

- `dup_sorted.py` — 10-2 과제 답 `has_dup_sorted` (정렬한 뒤 이웃끼리만 견주기)
- `selection.py` — `selection_sort`: 남은 칸에서 가장 작은 값을 골라 앞으로 (O(n²)) · 복사본을 정렬해요
- `merge.py` — `merge`(정렬된 두 리스트를 하나로 · O(n))와 `merge_sort`(반으로 나눠 재귀로 정렬하고 합치기 · O(n log n))
- `sort_time.py` — `random.shuffle`로 섞은 리스트를 세 방법으로 재기 (세 번 재서 가장 빠른 값)
- `dup.py` — 10-2와 같아요 · `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

실제 코드에서는 직접 만든 정렬 대신 `sorted`나 `list.sort()`를 쓰세요. 걸린 시간은 컴퓨터와 그때의 상태에 따라 달라요.
