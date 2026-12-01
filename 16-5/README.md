# 16-5 · 틀린 공식은 숫자가 잡아내요 — 소프트맥스 · 교차 엔트로피 · 그래디언트 확인 도구

「파이썬부터 LLM까지」 16-5편 코드예요. 16단원(미분 ② 그래디언트 · 야코비안 · 행렬 미적분)의 마지막 편이에요.

```bash
cd 16-5
uv run hw.py               # 16-4 과제 답 — |x|² + a · x의 그래디언트 2x + a · 바닥 -a/2
uv run softmax.py          # 점수 → 확률 · 합 1 · 점수에 100을 더해도 같은 확률
uv run loss.py             # 교차 엔트로피 손실 · 그래디언트 공식 p - y
uv run gradcheck.py        # 공식 = 수치 미분? 통과 · 통과 · 실패
uv run pytest -q           # test_hw.py 2개 + test_gradcheck.py 3개
```

- `diff.py` · `deriv.py` · `partial.py` · `grad.py` · `formulas.py` — 15단원과 16-1 · 16-4편에서 그대로 가져왔어요.
- `hw.py` — `f(x) = |x|² + a · x`(a = (1, −2, 3))와 그 그래디언트 공식 `2x + a`.
- `softmax.py` — `softmax(z)`: 점수를 확률로. 가장 큰 점수를 먼저 빼서 넘침(overflow)을 막아요.
- `loss.py` — `cross_entropy(z, k)`: 정답 k의 확률에 −log, `ce_grad(z, k)`: 손으로 구한 그래디언트 `softmax(z) - y`(y는 정답 칸만 1).
- `gradcheck.py` — `gradcheck(f, formula, p)`: 공식과 수치 미분의 상대 오차가 1e-6보다 작으면 통과.
- `test_gradcheck.py` — 확률의 합 = 1 · `ce_grad` 통과 · 틀린 공식은 실패.
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

교차 엔트로피를 소프트맥스 점수로 미분하면 `p - y`예요. 새 공식을 만들면 `gradcheck`로 한 번 확인해요.
