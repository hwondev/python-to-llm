# 14-4 · 원이 타원이 될 때 — 특잇값 분해 SVD · U Σ Vᵀ · 조각으로 더하기

「파이썬부터 LLM까지」 14-4편 코드예요. 14단원(고유값 · SVD · 저랭크)의 네 번째 편이에요.

```bash
cd 14-4
uv run hw.py               # 14-3 과제 답 — sing_values · np.linalg.svd와 같은 값
uv run ellipse.py          # 원 → 타원 · 가장 긴 길이 = 큰 특잇값
uv run svd.py              # A = U @ diag(s) @ Vt · A @ v = s × u
uv run shapes.py           # 3 × 2 행렬 · full_matrices=False · U의 마지막 열 = 왼쪽 영공간
uv run pieces.py           # 조각 k개 더하기 · 남은 차이 = 다음 특잇값
uv run pytest -q           # test_hw.py 2개 + test_svd.py 3개
```

- `hw.py` — `sing_values(A)`: `A.T @ A`의 고유값(`eigvalsh`)에서 작은 음수를 0으로 자르고 제곱근을 씌워 큰 것부터 돌려줘요.
- `ellipse.py` — 길이가 1인 벡터 3601개에 `A`를 곱하고, 가장 긴 · 가장 짧은 길이를 특잇값과 견줘요.
- `svd.py` — `np.linalg.svd`가 주는 `U`, `s`, `Vt`로 다시 조립하고, 정규 직교인지 확인해요. `Vt`의 줄이 `V`의 열이에요.
- `shapes.py` — 정사각이 아닌 행렬의 모양(`full_matrices`)과 `U`의 남는 열.
- `pieces.py` — 특잇값이 큰 조각부터 `k`개 더한 행렬과, 남은 차이의 크기(`np.linalg.norm(…, 2)`).
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

특잇값은 언제나 0 이상이고, `U`와 `V`의 부호는 짝으로 바뀌어도 같은 분해예요.
