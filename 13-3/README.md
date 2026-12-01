# 13-3 · 닿지 않으면, 그림자로 — 사영 · 정규방정식 · 가장 가까운 점

「파이썬부터 LLM까지」 13-3편 코드예요.

```bash
cd 13-3
uv run hw.py               # 13-2 과제 답 — reaches(내적으로) vs 랭크 견주기
uv run line.py             # 직선에 사영 · 직선 위 다른 점까지의 거리
uv run plane.py            # 평면에 사영 — b = [6, 15, 25] · 남은 차이 × 6 = (1, -2, 1)
uv run pytest -q           # test_hw.py 2개 + test_proj.py 3개
```

- `hw.py` — `reaches(A, b)`: 13-2 과제 답. 왼쪽 영공간 방향마다 b와 내적이 0인지 봐요.
- `proj.py`
  - `project_line(a, b)` — 그림자 = (a · b / a · a) × a.
  - `project(A, b)` — 정규방정식 `A.T @ A @ x = A.T @ b`를 풀어 그림자 `A @ x_hat`과 `x_hat`을 돌려줘요. 열들이 서로 독립일 때 써요.
- `null.py`는 13-2에서 가져왔고, `main.py`는 `uv init`이 만들어 준 첫 파일이에요.
