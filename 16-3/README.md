# 16-3 · 출력이 여러 개면 행렬이 돼요 — 야코비안 · 선형 근사 · 연쇄 법칙

「파이썬부터 LLM까지」 16-3편 코드예요. 16단원(미분 ② 그래디언트 · 야코비안 · 행렬 미적분)의 세 번째 편이에요.

```bash
cd 16-3
uv run hw.py               # 16-2 과제 답 — x² + y²의 점 (3, 4)에서 가장 가파른 길
uv run jacobian.py         # 극좌표 (r, θ) → (x, y)의 야코비안 = 손 계산
uv run linear.py           # A @ x의 야코비안 = A · 원소마다 제곱의 야코비안 = 대각 행렬
uv run chain.py            # 합성 함수의 야코비안 = 야코비안끼리의 곱
uv run pytest -q           # test_hw.py 2개 + test_jac.py 3개
```

- `diff.py` · `deriv.py` · `partial.py` · `grad.py` · `direction.py` — 15단원과 16-1 · 16-2편에서 그대로 가져왔어요.
- `hw.py` — 둥근 그릇 `x² + y²`의 그래디언트 · 가장 가파른 방향 · 원을 따라가는 방향의 기울기 0.
- `jacobian.py` — `jacobian(F, p)`: 출력마다 `grad`를 하나씩 구해 행으로 쌓아요. `polar(p)`: (r, θ) → (r cos θ, r sin θ).
- `linear.py` — 신경망 층의 곱하기 부분 `layer(x) = A @ x`와 원소마다 제곱 `square(x)`.
- `chain.py` — `square(polar(p))`의 야코비안을 한 번에 구한 값과, 따로 구해 곱한 값을 견줘요.
- `test_jac.py` — 극좌표 야코비안 = 손 계산 · `layer`의 야코비안 = A · 연쇄 법칙 = 야코비안의 곱.
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

출력 m개 · 입력 n개인 함수의 야코비안은 m × n 행렬이에요. i번째 행은 i번째 출력의 그래디언트예요.
