# 16-1 · 기울기가 방향마다 달라요 — 편미분 · 그래디언트 · 한 변수씩 미분하기

「파이썬부터 LLM까지」 16-1편 코드예요. 16단원(미분 ② 그래디언트 · 야코비안 · 행렬 미적분)의 첫 번째 편이에요.

```bash
cd 16-1
uv run hw.py               # 15-4 과제 답 — x²y를 x만 · y만 움직여 미분
uv run partial.py          # 수치 편미분 · x² + 3xy + y³ → (1, 2)에서 8 · 15
uv run grad.py             # 그래디언트 · x² + 3y² → (2x, 6y)
uv run pytest -q           # test_hw.py 2개 + test_grad.py 3개
```

- `diff.py` · `deriv.py` — 15단원의 차분 함수와 수치 미분기 `derivative`를 그대로 가져왔어요.
- `hw.py` — `f(x, y) = x**2 * y`를 lambda로 변수 하나짜리로 바꿔 `derivative`에 넘겨요.
- `partial.py` — `partial(f, p, i)`: i번째 변수만 움직이는 함수 `along`을 만들어 미분해요. `list(p)`로 복사해서 원래 점은 그대로 둬요.
- `grad.py` — `grad(f, p)`: 편미분을 변수 순서대로 모은 NumPy 배열.
- `test_grad.py` — 손 계산과 비교 · bowl의 그래디언트 · 원래 점이 그대로인지.
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

변수가 n개면 편미분도 n개라, 수치로 그래디언트를 구하려면 함수를 2n번 불러요. 학습에는 역전파를 쓰고, 수치 미분은 확인용이에요.
