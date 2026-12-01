# 13-1 · 닿는 b, 닿지 않는 b — 열공간 · 영공간 · 랭크 · 13단원 시작

「파이썬부터 LLM까지」 13-1편 코드예요. 13단원(사영과 최소제곱)의 첫 편이에요.

```bash
cd 13-1
uv run hw.py               # 12-4 과제 답 — lu_solve_many로 b 두 개를 한 번에
uv run reach.py            # b가 열공간에 닿는가 — A와 [A b]의 랭크 견주기
uv run pytest -q           # test_many.py 2개 + test_rank.py 3개
```

- `many.py` — `lu_solve_many(L, U, B)`: 12-4 과제 답. B의 열마다 `lu_solve`로 풀고 `np.column_stack`으로 다시 모아요.
- `rank.py` — `rank_by_hand(A, tol=1e-10)`: 소거하면서 피벗을 세요. 가장 큰 칸도 `tol`보다 작으면 그 열에는 피벗이 없다고 보고 다음 열로 넘어가요.
- `reach.py` — 1부터 9까지 행렬에 b = [6, 15, 24](닿아요)와 [6, 15, 25](안 닿아요)를 붙여서 랭크를 견줘요.
- `lu.py`는 12-4에서 가져왔고, `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

컴퓨터로 랭크를 셀 때는 아주 작은 값을 0으로 보는 문턱이 필요해요. 넘파이의 `matrix_rank`는 특잇값 분해로 세요.
