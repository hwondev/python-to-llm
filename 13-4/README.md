# 13-4 · 점 세 개, 직선 하나 — 최소제곱 · 직선 맞추기 · 곡선 맞추기

「파이썬부터 LLM까지」 13-4편 코드예요.

```bash
cd 13-4
uv run hw.py               # 13-3 과제 답 — proj_matrix · P @ b · P @ P == P · P.T == P
uv run three.py            # 점 세 개에 직선 — C, D · 남은 차이 · 제곱의 합 · 다른 직선과 견주기
uv run noisy.py            # 점 100개 — fit_line · np.polyfit · np.linalg.lstsq 같은 답
uv run curve.py            # 포물선 데이터에 1차 · 2차 · 3차 곡선 맞추기
uv run pytest -q           # test_hw.py 2개 + test_fit.py 3개
```

- `hw.py` — `proj_matrix(A)`: 13-3 과제 답. `A @ np.linalg.solve(A.T @ A, A.T)`.
- `fit.py`
  - `fit_line(t, y)` — 열 = 모두 1(절편) · t(기울기)로 A를 세우고 정규방정식을 풀어 (C, D)를 돌려줘요.
  - `columns(t, deg)` — 1, t, t², … deg제곱까지 열로 세워요.
  - `fit_poly(t, y, deg)` — 곡선도 열만 늘리면 같은 방법이에요.
- `np.polyfit`은 차수가 높은 쪽부터 돌려줘서 `[::-1]`로 뒤집어 견줘요.
- `proj.py`는 13-3에서 가져왔고, `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

열을 너무 늘리면 점을 외우는 과적합이 생겨요. 맞출 때 쓰지 않은 점으로 따로 재 보세요.
