# 18-1 · 열 배 정확하려면 백 배 던져요 — 큰 수의 법칙 · 평균의 흔들림 σ/√n

「파이썬부터 LLM까지」 18-1편 코드예요. 18단원(확률 ② 큰 수의 법칙 · 중심극한정리 · 신뢰구간)의 첫 편이에요.

```bash
cd 18-1
uv run hw.py               # 17-5 과제 답 — 메일 한 통 더하면 당첨 안내 441/941 → 정상 · 로그로 더해도 같은 답 4/4
uv run lln.py              # 10번 ~ 1,000,000번 던진 평균과 3.5의 차이
uv run spread.py           # n번 평균을 1,000번 모아 잰 흔들림 vs σ/√n
uv run why.py              # 두 번 평균의 분산 = 한 번 분산 ÷ 2 (분수로)
uv run sixes.py            # 6의 개수 차이는 커져도 비율 차이는 작아져요
uv run pytest -q           # test_hw.py 2개 + test_lln.py 2개
```

- `dice.py` — 17-1편에서 그대로 가져왔어요(시드 0 생성기 `rng` · `roll`).
- `rv.py` · `expect.py` · `var.py` — 17-3편에서 그대로 가져왔어요(`die` · `total` · `E` · `Var`).
- `bayes.py` · `mails.py` — 17-4 · 17-5편에서 그대로 가져왔어요.
- `hw.py` — 17-5 과제 답. `fit(train)`은 학습 메일을 받아 `classify`와 `log_pick`(로그로 더해 큰 쪽 고르기)을 돌려줘요.
- `lln.py` — 주사위 백만 번 · `np.cumsum`으로 지금까지의 평균.
- `spread.py` — `means(n)`: `roll((1000, n)).mean(axis=1)`로 n번 평균 1,000개. `sigma` = √(35/12).
- `why.py` — `mean2`: 두 번 던진 평균의 분포(값 ÷ 2, 확률 그대로).
- `sixes.py` — 지금까지 나온 6의 개수.
- `test_lln.py` — 두 번 평균의 분산이 딱 절반 · 100번 평균의 흔들림이 σ/10과 10% 안.
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

평균의 흔들림(표준오차)은 σ/√n이에요. 열 배 정확하려면 백 배 던져야 해요.
