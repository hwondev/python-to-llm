# 22-4 · 바쁜 날일 확률은 몇 %? — 로지스틱 회귀 · 시그모이드 · 로그 손실

「파이썬부터 LLM까지」 22-4편 코드예요. 22단원(선형 회귀)의 네 번째 편이에요.

```bash
cd 22-4
uv run hw.py               # 22-3 과제 답 — 묶음 3 · 10개 평균 시험 오차 · 뒤 20일 시험 R²
uv run busy.py             # 아메리카노 45잔 이상 = 바쁜 날 · 로그 손실 0.693 → 0.151 · 틀린 날 수
uv run days.py             # 기온 · 요일마다 바쁠 확률 막대 · 확률 50% 경계 기온
uv run pytest -q           # test_hw.py 2개 + test_logit.py 4개
```

- `logit.py` — `sigmoid(z) = 1 / (1 + exp(−z))` · `proba(coef, X)`(직선 식을 시그모이드로 감싼 확률) · `log_loss(p, y)` · `grad(coef, A, y) = A.T @ (확률 − 정답) / n` · `fit_logit(X, y, lr, steps)`(22-2의 경사 하강 그대로, 0에서 출발).
- `busy.py` — 잔 수가 45 이상이면 1인 정답을 만들고, 표준화한 특징으로 0 · 10 · 100 · 1000걸음 맞춰요. 직선 회귀 + 45잔 기준과 틀린 날 수를 견줘요.
- `days.py` — `bar(p)`(열 칸 막대) · 새 날도 배울 때의 평균 · 표준편차로 표준화 · `unscale`로 되돌려 확률 50% 경계(직선 식 = 0) 기온을 구해요.
- `linreg.py` · `compare.py` · `gdreg.py` · `scale.py` · `resid.py` · `score.py` · `cv.py` · `report.py` · `xy.py` · `table.py` · `fill.py` · `leak.py` · `prices.csv` · `cafe.csv` · `make_cafe.py` — 22-3에서 가져왔어요. `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

바쁜 날 기준(45잔)은 이 편에서 정한 값이에요. 기준을 바꾸면 바쁜 날 수와 경계 기온도 달라져요.
