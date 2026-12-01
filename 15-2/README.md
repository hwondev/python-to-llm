# 15-2 · 앞뒤로 재면 오차가 백 배 줄어요 — 테일러 급수 · 중심 차분 · 오차의 차수

「파이썬부터 LLM까지」 15-2편 코드예요. 15단원(미분 ① 변화율 · 연쇄 법칙 · 테일러)의 두 번째 편이에요.

```bash
cd 15-2
uv run hw.py               # 15-1 과제 답 — central · 앞뒤로 한 걸음씩
uv run taylor.py           # 지수 함수의 테일러 급수 · 항을 늘리면 e에 다가가요
uv run sine.py             # 사인을 항 1 · 2 · 3개로 어림 · 0에서 멀수록 틀려요
uv run order.py            # forward vs central 차이 · h ÷ 10 → ÷ 10 vs ÷ 100
uv run pytest -q           # test_hw.py 2개 + test_taylor.py 3개
```

- `diff.py` — 15-1편의 `forward(f, x, h=1e-6)`를 그대로 가져왔어요.
- `hw.py` — `central(f, x, h=1e-5)`: 중심 차분 `(f(x + h) - f(x - h)) / (2 * h)`, 그리고 세제곱 함수 `cube`.
- `taylor.py` — `taylor_exp(x, n)`: `x**k / k!`을 항 n개까지 더해요.
- `sine.py` — 사인의 테일러 급수 `x − x³/6 + x⁵/120`을 항 1 · 2 · 3개로 견줘요.
- `order.py` — x³을 2에서 h = 0.1, 0.01, 0.001로 재서 두 방법의 차이를 나란히 찍어요.
- `test_taylor.py` — 항 12개면 e에 1e-8 안으로 · central은 이차(÷ 100) · forward는 일차(÷ 10).
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

전진 차분의 오차는 약 f″·h/2, 중심 차분의 오차는 약 f‴·h²/6이에요. h를 너무 작게 잡으면 반올림 오차가 커지는 건 15-4편에서 다뤄요.
