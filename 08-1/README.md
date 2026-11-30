# 08-1 · 자기를 부르는 함수 — 재귀 · 바닥 조건 · 콜 스택 · RecursionError

「파이썬부터 LLM까지」 08-1편 코드예요.

```bash
cd 08-1
uv run countdown.py       # 3 · 2 · 1 · 발사! — 가장 간단한 재귀
uv run countdown_loop.py  # 같은 일을 while로
uv run fact.py            # 팩토리얼 — 재귀 vs 반복문
uv run trace.py           # 콜 스택을 계단으로 찍기
uv run stack.py           # 가장 깊은 곳에서 일부러 에러 → Traceback으로 스택 읽기
uv run forever.py         # 바닥 조건 없음 → RecursionError (출력이 천 줄 넘어요)
uv run total.py           # 리스트의 합 · 거꾸로 리스트
uv run nested.py          # 리스트 속 리스트 더하기
uv run pytest -q          # test_recur.py 3개 + test_wordgram.py 3개
```

`wordgram.py` · `sentences.py` · `test_wordgram.py`는 07-3 과제 답(`max_words`)이에요. `main.py`는 `uv init`이 만들어 준 첫 파일이에요.
