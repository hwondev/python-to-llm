# 15-4 · 걸음이 너무 작아도 틀려요 — 수치 미분기 · 반올림 오차 · 가장 좋은 걸음

「파이썬부터 LLM까지」 15-4편 코드예요. 15단원(미분 ① 변화율 · 연쇄 법칙 · 테일러)의 마지막 편이에요.

```bash
cd 15-4
uv run hw.py               # 15-3 과제 답 — droot(x) = x / √(1 + x²)
uv run sweep.py            # h = 0.1 → 1e-15 · 오차가 줄다가 도로 커져요
uv run graph.py            # 맞는 자릿수를 글자 막대로 · 오차 그래프
uv run deriv.py            # 수치 미분기 derivative · x = 1e12에서도 정확
uv run pytest -q           # test_hw.py 2개 + test_deriv.py 3개
```

- `diff.py` — 앞 편들의 `forward(f, x, h=1e-6)`와 `central(f, x, h=1e-5)`예요.
- `hw.py` — `root(x) = √(1 + x²)`와 연쇄 법칙으로 구한 `droot(x)`.
- `sweep.py` — 사인의 기울기를 x = 1에서 h를 열 배씩 줄여 가며 두 방법으로 재요.
- `graph.py` — 오차를 맞는 자릿수(−log10)로 바꿔 `#` 막대로 그려요. 그림 라이브러리는 쓰지 않아요.
- `deriv.py` — `derivative(f, x, method="central")`: 걸음을 forward는 √ε, central은 ∛ε로 잡고 `max(1, |x|)`를 곱해요.
- `test_deriv.py` — 사인 · 지수 함수 · forward 방법 · 큰 x.
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

걸음을 줄이면 자른 오차는 줄지만 반올림 오차(약 ε / h)는 커져요. 두 오차가 비슷해지는 곳이 가장 좋은 걸음이에요.
