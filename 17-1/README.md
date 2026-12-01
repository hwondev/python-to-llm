# 17-1 · 확률을 던져서 재요 — 표본공간 · 사건 · 상대도수 · 난수 생성기

「파이썬부터 LLM까지」 17-1편 코드예요. 17단원(확률 ① 확률변수 · 기댓값 · 베이즈)의 첫 편이에요.

```bash
cd 17-1
uv run hw.py               # 16-5 과제 답 — 점수 (1, 2, 3) · 정답 2 → 손실 0.4076 · 그래디언트 (0.09, 0.2447, −0.3348)
uv run dice.py             # 주사위 60 · 6,000 · 600,000번 → 눈마다 비율이 1/6에 가까워져요
uv run events.py           # 사건의 확률: 세어서 구한 값(분수) = 던져서 잰 값?
uv run two_dice.py         # 주사위 두 개의 합 · 36가지를 세기 vs 100,000번 던지기
uv run pytest -q           # test_hw.py 2개 + test_prob.py 3개
```

- `diff.py` · `deriv.py` · `partial.py` · `grad.py` · `formulas.py` · `softmax.py` · `loss.py` · `gradcheck.py` — 15 · 16단원에서 그대로 가져왔어요(과제 답에 써요).
- `hw.py` — 16-5 과제 답: 소프트맥스 확률 · 손실 · 그래디언트 · gradcheck · 점수에 5를 더해도 같음 · 정답이 0이면 손실 2.4076.
- `dice.py` — `np.random.default_rng(0)` 난수 생성기 · `roll(n)`: 주사위 n번 · `freq(rolls)`: 눈마다 비율(상대도수).
- `events.py` — 표본공간 `S = range(1, 7)` · 사건 = 참/거짓을 돌려주는 함수 · `exact(event)`: 세어서 구한 확률(`Fraction`).
- `two_dice.py` — `Counter`로 36가지 합을 세고, 던진 결과와 견줘 `#` 막대로 그려요.
- `test_prob.py` — 비율의 합 = 1 · 덧셈 법칙 P(A 또는 B) = P(A) + P(B) − P(A 그리고 B) · 합이 7일 확률 = 1/6.
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

확률은 세어서 구할 수도 있고, 컴퓨터로 많이 던져서 잴 수도 있어요. 많이 던질수록 둘이 가까워져요.
