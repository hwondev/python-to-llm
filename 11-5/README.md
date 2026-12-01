# 11-5 · 같은 행렬 곱, 이천팔백 배 — 리스트 vs NumPy · BLAS · float32 · 크기별 측정 · 11단원 마무리

「파이썬부터 LLM까지」 11-5편 코드예요. 11단원(NumPy 배열)의 마지막 편이에요.

```bash
cd 11-5
uv run hw.py               # 11-4 과제 답 — normalize_rows (keepdims로 줄마다 합 1)
uv run mm_compare.py       # n = 200 — 10단원 리스트 행렬 곱 vs int64 @ vs float64 @ · 막대
uv run big.py              # n = 1000 — float64 vs float32
uv run sizes.py            # n = 2 · 10 · 50 · 200 — 크기마다 몇 배 빠른지
uv run pytest -q           # test_rows.py 2개 + test_numpy_mm.py 2개
```

- `rows.py` — 11-4 과제 답 (`X / X.sum(axis=1, keepdims=True)`)
- `mm_compare.py` — 10단원의 `square` · `matmul_fast`로 만든 리스트 행렬 곱과, 같은 숫자를 담은 `int64` · `float64` 배열의 `@`를 나란히 재요. 실수 행렬 곱은 넘파이가 BLAS에 맡겨요.
- `big.py` · `sizes.py` — 크기를 키우고 줄여 가며 재 봐요. 작은 행렬에서는 넘파이에 부탁하는 준비 시간 때문에 차이가 작아요.
- `test_numpy_mm.py` — 리스트 행렬 곱과 넘파이의 답이 같은지, 실수로 바꿔 곱해도 같은 값인지
- `vector.py` · `matrix.py` · `square.py` · `fast.py`는 10-4에서 그대로 가져왔어요. `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

내 넘파이가 어떤 BLAS를 쓰는지는 이렇게 볼 수 있어요.

```python
import numpy as np
np.show_config(mode="dicts")["Build Dependencies"]["blas"]["name"]
```

걸린 시간은 컴퓨터와 그때의 상태에 따라 달라요.
