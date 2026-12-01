# 10-2 · 백만 개에서 스무 걸음 — 빅오 · O(n²) · 리스트 vs 딕셔너리 · 이진 탐색 O(log n)

「파이썬부터 LLM까지」 10-2편 코드예요.

```bash
cd 10-2
uv run mv_time.py          # 10-1 과제 답 — M @ v를 n = 200 · 400 · 800 · 1600으로 재기 (두 배면 4배쯤)
uv run steps_table.py      # 하나씩 찾기 vs 반씩 찾기의 걸음 수 (백만 개에서 20걸음)
uv run dup_time.py         # 짝 비교 O(n²) vs 딕셔너리 O(n) 시간 재기
uv run pytest -q           # test_search.py 3개
```

- `search.py` — `linear_search`(앞에서부터 하나씩)와 `binary_search`(정렬된 리스트를 반씩 좁히기). 둘 다 (칸 번호, 걸음 수)를 돌려주고, 없으면 칸 번호가 -1이에요.
- `dup.py` — 같은 값이 있는지: `has_dup_slow`(모든 짝 견주기 · O(n²))와 `has_dup_fast`(딕셔너리로 한 번 훑기 · O(n))
- `mv_time.py` — 과제 답 · `steps_table.py` — 크기별 걸음 수 표 · `dup_time.py` — 두 방법 시간 재기
- `vector.py` · `matrix.py` · `square.py` — 10-1과 같아요 · `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

이진 탐색은 정렬된 리스트에서만 맞는 답을 줘요. 걸린 시간은 컴퓨터와 그때의 상태에 따라 달라요.
