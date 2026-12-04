# 22-5 · 모델을 갈아 끼우는 두 이름 — fit · predict · 모델 클래스 · 파이프

「파이썬부터 LLM까지」 22-5편 코드예요. 22단원(선형 회귀)의 마지막 편이에요.

```bash
cd 22-5
uv run hw.py               # 22-4 과제 답 — 기준 50잔 경계 기온 · 차가 바쁜 날(기온 계수 마이너스)
uv run evaluate.py         # 같은 cross_val로 직선 · 로지스틱 · 많은 쪽 찍기를 시험
uv run pytest -q           # test_hw.py 2개 + test_models.py 4개
```

- `models.py` — 모든 모델이 `fit(X, y)`으로 배우고 `predict(X)`로 답해요. `fit`은 `return self`로 자기 자신을 돌려줘요.
  - `Line` — 직선 회귀(lstsq) · `Logistic` — 로지스틱 회귀(22-4의 `fit_logit`) · `proba` · `Majority` — 비교용, 배운 기록에서 더 많은 쪽만 찍어요.
  - `Scaler` — `fit`에서 평균 · 표준편차를 기억하고 `transform`으로 바꿔요 · `Pipe(scaler, model)` — 표준화 → 모델 이어 붙이기(9-3의 Chain과 같은 생각).
- `evaluate.py` — `accuracy(y_hat, y)` · `cross_val(make, X, y, score, k=5)`(모델을 만드는 함수와 점수 함수를 받아 묶음마다 새 모델로 시험해요. `Line`을 넣으면 22-3의 `cv_rmse`와 같은 숫자예요).
- 나머지 파일은 22-4에서 가져왔어요. `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

모델 이름(fit · predict)과 이어 붙이기(Pipe)는 머신러닝 라이브러리들이 흔히 쓰는 모양을 따라 직접 만든 것이에요.
