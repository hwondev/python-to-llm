# 05-2 · b에 붙였는데 a가 바뀌었다? — 가변성 · aliasing · 얕은 복사 · 깊은 복사

「파이썬부터 LLM까지」 05-2편 코드예요. 영상에 나온 파일은 이렇게 실행해요.

```bash
cd 05-2
uv run calls.py
uv run bag.py
uv run table.py
uv run grow.py
```

`grow.py`가 찍는 바이트 수는 파이썬 버전 · 컴퓨터에 따라 다를 수 있어요.
`main.py`는 `uv init`이 만들어 준 첫 파일이에요.
