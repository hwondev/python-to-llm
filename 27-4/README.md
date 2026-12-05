# 27-4 · 뉴런 하나에서 신경망까지 — Neuron · Layer · MLP · 네 점 학습

「파이썬부터 LLM까지」 27-4편 코드예요. 27단원(자동 미분 엔진을 직접 만들기)의 네 번째 편이에요.

```bash
cd 27-4
uv run hw.py               # 27-3 과제 답 — x2 2 → o -0.9217 · w2.grad 0.3011 · exp(1)의 grad = 수치 미분
uv run one.py              # 뉴런 하나 — 무게 두 개 · 편향 · 출력 0.7752 · 배울 값 3개
uv run layer.py            # 층 하나(입력 2 → 뉴런 3) — 출력 3개 · 배울 값 9개
uv run mlp.py              # 2 → 4 → 4 → 1 신경망 — 배울 값 12 + 20 + 5 = 37개
uv run train.py            # 네 점 학습 — 40걸음에 손실 1.39 → 0.018
uv run pytest -q           # test_hw.py 2개 + test_nn.py 4개
```

- `nn.py` — `Neuron`(입력마다 무작위 무게 · 편향 0 · `__call__`으로 tanh 출력 · `parameters`), `Layer`(같은 입력을 받는 뉴런 여럿), `MLP`(층 쌓기 · 앞 층 출력이 다음 층 입력)예요.
- `value.py` — 27-3의 `Value`에 과제 ②의 `exp`를 더했어요.
- `one.py` · `layer.py` · `mlp.py` · `train.py` — 뉴런 하나, 층 하나, 신경망, 학습이에요.
- 나머지 파일은 27-3까지에서 가져왔어요. `main.py`는 `uv init`이 만들어 준 첫 파일이에요.
