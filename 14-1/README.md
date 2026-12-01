# 14-1 · 방향이 그대로인 벡터 — 고유값 · 고유벡터

「파이썬부터 LLM까지」 14-1편 코드예요. 14단원(고유값 · SVD · 저랭크)의 첫 편이에요.

```bash
cd 14-1
uv run hw.py               # 13-5 과제 답 — orth_basis · 방향의 개수 = 랭크
uv run stay.py             # [[2, 1], [1, 2]]에 벡터 다섯 개 — 방향이 그대로인 건 둘
uv run eig.py              # np.linalg.eigh — A @ x = λ x · 합 = 대각합 · 곱 = det
uv run powers.py           # (1, 0)에 A를 여덟 번 — 고유값 3의 방향으로 모여요
uv run pytest -q           # test_hw.py 2개 + test_eig.py 3개
```

- `hw.py` — `orth_basis(A, tol=1e-10)`: 그림자를 두 번 빼고, 남은 길이가 `tol`보다 길 때만 방향을 모아요.
- `stay.py` — 곱한 결과가 `v`의 몇 배인지 `(w @ v) / (v @ v)`로 구하고, 그 배수만큼 늘인 `v`와 같은지 봐요.
- `eig.py` — 대칭 행렬이라 `eigh`를 써요. 고유값은 작은 것부터 나와요.
- `powers.py` — 곱할 때마다 `v`와 그 방향(`v / 길이`)을 찍어요.
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

넘파이 2.5의 `np.linalg.eig`는 고유값을 복소수(`3.+0.j`)로 돌려줘요. 대칭 행렬이면 `eigh`가 실수로 돌려주지만, 대칭인지는 확인하지 않으니 대칭이 아닌 행렬에는 `eig`를 써요.
