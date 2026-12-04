# 19-1 · 앞면 7번이면 p는 0.7 — 최대우도 · 로그 가능도 · 손실

「파이썬부터 LLM까지」 19-1편 코드예요. 19단원(언어 모델의 목표 — 최대우도 · 엔트로피 · KL)의 첫 편이에요.

```bash
cd 19-1
uv run hw.py               # 18-4 과제 답 — 80 vs 90 · 100문제 · 제곱 규칙 45,000문제
uv run like.py             # 앞면 7 / 10 — p마다 가능도
uv run grid.py             # p = 0.00 ~ 1.00 → 가장 그럴듯한 p
uv run big.py              # 10,000번 곱하기 → 0.0 · 로그 더하기
uv run nll.py              # 음의 로그 가능도(손실) · 기울기
uv run first.py            # 이름 첫 글자 — 센 비율 vs 고르게
uv run pytest -q           # test_hw.py 2개 + test_mle.py 2개
```

- `dice.py` · `ci.py` · `models.py` · `compare.py` — 18-4편에서 그대로 가져왔어요(과제 답에 써요).
- `names.py` — 05-3편 bigram.py의 이름 60개.
- `diff.py` — `central`: 15-2편의 중심 차분.
- `hw.py` — 18-4 과제 답. `wins(pa, pb, n)`: B가 나아요가 나온 횟수.
- `like.py` — `likelihood(p)`: 앞면 확률이 p라면 이 결과가 나올 확률(가능도).
- `grid.py` — p 101개의 가능도 · `np.argmax`로 가장 큰 p.
- `big.py` — 확률 10,000개를 곱하면 0.0, 로그를 더하면 −6108.6.
- `nll.py` — `loss(p)`: 음의 로그 가능도 평균 — p = 0.7에서 가장 작아요.
- `first.py` — 첫 글자를 세서 센 비율(최대우도)과 고르게의 로그 가능도를 견줘요.
- `test_mle.py` — p = 0.7 · 기울기 0 · 센 비율이 가장 그럴듯해요.
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

가능도가 가장 큰 값을 고르는 게 최대우도예요. 마이너스를 붙인 로그 가능도가 곧 손실이에요.
