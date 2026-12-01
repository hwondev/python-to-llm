# 09-4 · 직선 너머의 문제 XOR — 행렬 · M @ v · 전치 · Linear 층 · 09단원 완성

「파이썬부터 LLM까지」 09-4편 코드예요.

```bash
cd 09-4
uv run xor.py         # Linear → ReLU → Linear로 XOR 네 가지 모두 맞히기 (09단원 결과물)
uv run python         # 대화창에서 from matrix import Matrix · from layers import Linear
uv run pytest -q      # test_clip.py 2개(09-3 과제 답) + test_matrix.py 3개 + test_xor.py 1개
```

- `matrix.py` — Matrix · shape · __repr__ · __eq__ · transpose · __matmul__(행렬 @ 벡터 = 행마다 내적 · 행렬 @ 행렬 = 열마다 행렬 @ 벡터)
- `layers.py` — 09-3의 Layer · Scale · Shift · ReLU · Chain + 과제 답 Clip + Linear(W, b) = W @ v + b
- `vector.py` — 09-3과 같아요
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.
