# 14-3 · 고유값만 거듭제곱하면 — 대각화 · 대칭 행렬 · 피보나치

「파이썬부터 LLM까지」 14-3편 코드예요. 14단원(고유값 · SVD · 저랭크)의 세 번째 편이에요.

```bash
cd 14-3
uv run hw.py               # 14-2 과제 답 — second · 고유값 5, 3, 1 → 5와 3
uv run diag.py             # A @ X == X @ L · X @ L @ inv(X) == A
uv run powers.py           # X Lᵏ X⁻¹ vs matrix_power — k = 2, 10, 20
uv run sym.py              # 대칭 행렬 — Q.T @ Q == I · S == Q L Q.T · 바깥곱의 합
uv run fib.py              # 피보나치 = 행렬의 거듭제곱 · 황금비ⁿ / √5
uv run pytest -q           # test_hw.py 1개 + test_diag.py 3개
```

- `power.py` — 14-2의 `power(A, steps=100)` 그대로예요.
- `hw.py` — `second(A)`: 가장 큰 고유값 곱하기 바깥곱 `np.outer(v, v)`를 빼고 `power`를 다시 돌려요(대칭 행렬일 때 돼요).
- `diag.py` · `powers.py` — `[[1, 2], [0, 3]]`을 고유벡터 행렬 `X`와 대각 행렬 `L`로 쪼개고, 고유값만 거듭제곱해서 다시 조립해요.
- `sym.py` — 무작위 대칭 행렬을 `np.linalg.eigh`로 쪼개요. 고유벡터들은 서로 직각이에요.
- `fib.py` — `[[1, 1], [1, 0]]`의 n제곱으로 피보나치 수를 구해요.
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

고유벡터가 모자란 행렬(예: `[[1, 1], [0, 1]]`)은 대각화할 수 없어요. 대칭 행렬은 언제나 직각인 고유벡터로 쪼갤 수 있어요.
