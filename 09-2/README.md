# 09-2 · 기호에 숨은 메서드 — 매직 메서드로 + · * · @ · == 붙이기 · 몇 칸이든 Vector · dataclass

「파이썬부터 LLM까지」 09-2편 코드예요.

```bash
cd 09-2
uv run vec2.py        # 09-1 과제 답 — dot 메서드로 내적 (11 · 직각이면 0)
uv run no_rmul.py     # __rmul__이 없으면 2 * v에서 TypeError
uv run point.py       # @dataclass가 __init__ · __repr__ · __eq__를 대신 만들어 줘요
uv run python         # 대화창에서 from vector import Vector
uv run pytest -q      # test_vec2.py 2개 + test_vector.py 2개
```

`vector.py`가 오늘의 결과물이에요 — 수가 몇 개든 받는 Vector · __repr__ · __eq__ · __len__ · __getitem__ · __add__ · __mul__ · __rmul__ · __matmul__(@ 내적) · length.
`main.py`는 `uv init`이 만들어 준 첫 파일이에요.
