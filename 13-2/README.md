# 13-2 · 같은 숫자, 두 번의 직각 — 네 부분공간 · 직교 · 왼쪽 영공간 · rref

「파이썬부터 LLM까지」 13-2편 코드예요.

```bash
cd 13-2
uv run hw.py               # 13-1 과제 답 — independent_columns
uv run orth.py             # 줄마다 n과 내적 · 열마다 y와 내적 · 평면 규칙 y @ b
uv run spaces.py           # 줄 3개 · 열 4개 행렬의 네 부분공간과 차원
uv run pytest -q           # test_hw.py 2개 + test_null.py 2개
```

- `hw.py` — `independent_columns(A)`: 13-1 과제 답. 왼쪽부터 열을 담으며 `matrix_rank`가 늘어난 열의 번호만 남겨요.
- `null.py`
  - `rref(A, tol=1e-10)` — 소거를 끝까지 해요. 피벗은 1, 피벗의 위아래 칸은 0. 계단 R과 피벗 열 번호를 돌려줘요.
  - `null_basis(A)` — 자유 열마다 영공간 방향을 하나씩 만들어 줄로 모아요. `null_basis(A.T)`는 왼쪽 영공간이에요.
- `orth.py` — 영공간 벡터는 모든 줄과, 왼쪽 영공간 벡터는 모든 열과 직각(내적 0)이에요.
- `spaces.py` — 네 부분공간의 차원: 열공간 r · 영공간 (열 개수 − r) · 줄 공간 r · 왼쪽 영공간 (줄 개수 − r).
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.
