# 22-2 · 만 걸음 vs 백 걸음 — 경사 하강으로 회귀 · 조건수 · 특징 표준화

「파이썬부터 LLM까지」 22-2편 코드예요. 22단원(선형 회귀)의 두 번째 편이에요.

```bash
cd 22-2
uv run hw.py               # 22-1 과제 답 — 금요일 기울기 0 근처 · 차 30도 주말 14.8잔 vs 15도 평일 23.2잔
uv run gdreg.py            # 원래 단위로 경사 하강 (lr 0.001 · 만 걸음에도 lstsq에 못 미쳐요)
uv run bowl.py             # 손실 그릇의 고유값 · 조건수 12,260 → 표준화 1.8 · 학습률 한계
uv run scale.py            # 표준화 + 경사 하강 (lr 0.1 · 백 걸음) → 원래 단위로 되돌리면 lstsq와 같은 답
uv run pytest -q           # test_hw.py 2개 + test_gdreg.py 3개
```

- `gdreg.py` — `mse(coef, A, y)` · `grad(coef, A, y) = 2 * A.T @ (A @ coef - y) / n`(20-4 직선 기울기를 열마다로 넓힌 식) · `gd(A, y, lr, steps)`(0에서 출발).
- `bowl.py` — `curvature(A)`: `2 * A.T @ A / n`의 고유값(`np.linalg.eigvalsh`) — 가장 큰 값이 학습률 한계(2 / 최댓값), 최댓값 / 최솟값이 조건수(20-2).
- `scale.py` — `standardize(X)`(열마다 평균 0 · 표준편차 1, 평균과 표준편차도 돌려줘요) · `unscale(coef, mu, sd)`(기울기 = 표준화 계수 / 표준편차, 절편 = 표준화 절편 − Σ 기울기 × 평균).
- `linreg.py` · `compare.py` · `report.py` · `xy.py` · `table.py` · `fill.py` · `leak.py` · `prices.csv` · `cafe.csv` · `make_cafe.py` — 22-1에서 가져왔어요. `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

기온 열(20도 안팎)이 주말 열(0 · 1)과 1 열보다 훨씬 커서 손실 그릇이 한쪽으로 길쭉해요. 표준화하면 그릇이 둥글어져 학습률을 백 배 키울 수 있어요.
