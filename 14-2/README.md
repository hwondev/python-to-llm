# 14-2 · 곱하기만 되풀이했더니 — 거듭제곱법 · 수렴 빠르기 · 페이지 순위

「파이썬부터 LLM까지」 14-2편 코드예요. 14단원(고유값 · SVD · 저랭크)의 두 번째 편이에요.

```bash
cd 14-2
uv run hw.py               # 14-1 과제 답 — power · [[2, 1], [1, 2]] → 3 · eigh와 같은 값
uv run speed.py            # 고유값 3과 b — 비율이 1에 가까울수록 오래 걸려요
uv run rank.py             # 페이지 네 개짜리 웹의 순위
uv run big.py              # 2000 × 2000 — power 50번 vs eigvalsh
uv run pytest -q           # test_hw.py 2개 + test_pm.py 3개
```

- `hw.py` — `power(A, steps=100)`: 모두 1인 벡터에서 시작해서 곱하고 길이로 나누기를 되풀이하고, `v @ A @ v`로 고유값을 어림해요.
- `pm.py`
  - `with_eigs(a, b)` — (1, 1) 방향 고유값이 `a`, (1, −1) 방향 고유값이 `b`인 행렬.
  - `steps_needed(A, tol=1e-6)` — 앞뒤 방향의 차이가 `tol`보다 작아질 때까지 곱한 횟수.
  - `link_matrix(links)` · `pagerank(links, d=0.85, steps=50)` — 열마다 합이 1인 링크 행렬과, 건너뛰기를 섞은 거듭제곱법.
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

거듭제곱법은 값이 아니라 크기가 가장 큰 고유값을 찾아요. 크기가 같은 고유값이 둘이면 모이지 않고, 출발 벡터에 그 방향의 성분이 없으면 다른 고유값을 찾아요. `big.py`의 시간은 컴퓨터마다 달라요.
