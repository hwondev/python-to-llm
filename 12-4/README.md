# 12-4 · 역행렬로 풀면 어긋나요 — A = LU · 역행렬 · inv vs solve · 12단원 마무리

「파이썬부터 LLM까지」 12-4편 코드예요. 12단원(선형대수)의 마지막 편이에요.

```bash
cd 12-4
uv run hw.py               # 12-3 과제 답 — lu(A) → L, U · L @ U == A
uv run many_b.py           # b 100개 — 하나씩 100번 vs solve(A, B) 한 번
uv run inv_vs_solve.py     # 까다로운 행렬(힐베르트) — inv @ b vs solve · 빠르기
uv run pytest -q           # test_lu.py 2개 + test_solve.py 2개
```

- `lu.py`
  - `lu(A)` — 12-3 과제 답. 소거하면서 쓴 배수를 `L`(대각선 1)에 적어 둬요. 줄 바꾸기는 없어요.
  - `forward_sub(L, b)` — 앞으로 대입. 맨 위 줄부터.
  - `back_sub(U, c)` — 뒤로 대입. 맨 아래 줄부터(12-3과 같아요).
  - `lu_solve(L, U, b)` — `L y = b`, 그다음 `U x = y`.
- `many_b.py` — 같은 A에 b가 여러 개일 때. b를 열로 모아 `np.linalg.solve(A, B)`에 한 번에 넘겨요.
- `inv_vs_solve.py` — 역행렬을 곱한 답과 `solve`의 답을 정확도 · 빠르기로 견줘요.
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

우리 `lu`는 줄을 바꾸지 않아서 피벗이 0이거나 아주 작은 행렬에서는 틀릴 수 있어요. 코드에서 연립방정식을 풀 때는 `np.linalg.solve`를 써요.

걸린 시간은 컴퓨터와 그때의 상태에 따라 달라요.
