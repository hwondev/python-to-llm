# 09-3 · 같은 코드는 한 번만 — 상속으로 신경망 층 만들기 · super() · ReLU · Chain

「파이썬부터 LLM까지」 09-3편 코드예요.

```bash
cd 09-3
uv run before.py      # 상속 없이 쓴 Scale · Shift — 같은 코드가 되풀이돼요
uv run layers.py      # 오늘의 결과물 — Layer 부모 · Scale · Shift · ReLU · Chain
uv run nosuper.py     # super().__init__()을 빼먹으면 → AttributeError
uv run python         # 대화창에서 from layers import Scale, ReLU, Chain
uv run pytest -q      # test_sub.py 2개(09-2 과제 답) + test_layers.py 3개
```

`vector.py`는 09-2의 Vector에 과제 답 `__sub__`(빼기)를 더한 거예요.
`main.py`는 `uv init`이 만들어 준 첫 파일이에요.
