# 22-3 · 한 번 시험은 운, 다섯 번이면 실력 — 잔차 · 결정 계수 · 교차 검증

「파이썬부터 LLM까지」 22-3편 코드예요. 22단원(선형 회귀)의 세 번째 편이에요.

```bash
cd 22-3
uv run hw.py               # 22-2 과제 답 — lr 0.5는 10걸음에 lstsq 답 · lr 0.8은 손실 227 · 화씨여도 표준화 계수 그대로
uv run resid.py            # 잔차 — 기온만 쓰면 주말 +5.40 · 평일 −1.96 → 주말을 넣으면 0
uv run score.py            # 결정 계수 R² — 메뉴마다 기온만 → 기온 + 주말
uv run cv.py               # 교차 검증 — 묶음 5개 시험 오차와 평균
uv run pytest -q           # test_hw.py 2개 + test_eval.py 4개
```

- `resid.py` — `residuals(coef, X, y) = y - predict(coef, X)`(잔차 = 정답 − 예측), 주말 · 평일 · 요일마다 잔차 평균.
- `score.py` — `r2(y_hat, y) = 1 - 모델 오차 제곱합 / 평균만 쓸 때 오차 제곱합`.
- `cv.py` — `folds(n, k) = np.arange(n) * k // n`(날마다 묶음 번호 0 ~ k−1) · `cv_rmse(X, y, k=5)`(묶음마다 한 번씩 시험, 나머지로 배우기).
- `linreg.py` · `compare.py` · `gdreg.py` · `scale.py` · `report.py` · `xy.py` · `table.py` · `fill.py` · `leak.py` · `prices.csv` · `cafe.csv` · `make_cafe.py` — 22-2에서 가져왔어요. `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

카페 데이터는 날짜 순서대로 놓여 있어서 묶음도 날짜 순서로 나눠요. 섞어서 나누는 방법도 있지만 이번 편에서는 순서 그대로 써요.
