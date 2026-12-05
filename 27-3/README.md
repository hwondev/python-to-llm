# 27-3 · 숫자와 섞고 거듭제곱 · 나누기 · tanh까지 — 계산 늘리기 · grad 검사

「파이썬부터 LLM까지」 27-3편 코드예요. 27단원(자동 미분 엔진을 직접 만들기)의 세 번째 편이에요.

```bash
cd 27-3
uv run hw.py               # 27-2 과제 답 — 걸음 0.05는 출렁여도 빨리 · 0.07은 터짐 · 점 네 개 → 2.102 · 0.995
uv run mix.py              # 2 * a + 1 → 7 · 10 - a / 2 → 8.5 · sum([a, a, a]) → grad 3
uv run power.py            # x ** 3 → grad 12 · 1 / x → grad -0.0625
uv run tanh.py             # tanh와 grad — 0에서 1 · 3에서 0.0099
uv run neuron.py           # 뉴런 하나 — x2가 0이면 w2.grad도 0
uv run check.py            # grad 검사 — 역전파와 수치 미분이 소수점 여섯 자리까지 같아요
uv run short.py            # 27-2 fit.py를 sum 한 줄로 — 같은 숫자
uv run pytest -q           # test_hw.py 2개 + test_ops.py 4개
```

- `value.py` — 27-2의 `Value`에 `wrap`(숫자를 Value로 감싸기), 자리 바꾼 계산(`__radd__` · `__rsub__` · `__rmul__`), 거듭제곱 `__pow__`, 나누기 `__truediv__` · `__rtruediv__`(곱하기와 거듭제곱을 조립해서 새 back 없이), `tanh`를 더했어요.
- `mix.py` · `power.py` · `tanh.py` · `neuron.py` · `check.py` · `short.py` — 숫자 섞기, 거듭제곱 · 나누기, tanh, 뉴런 하나, grad 검사, 짧아진 학습 고리예요.
- 나머지 파일은 27-2까지에서 가져왔어요. `main.py`는 `uv init`이 만들어 준 첫 파일이에요.
