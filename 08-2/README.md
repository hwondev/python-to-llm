# 08-2 · 같은 계산을 7,873배 빠르게 — 하노이 탑 · 피보나치 · 메모이제이션 · cache

「파이썬부터 LLM까지」 08-2편 코드예요.

```bash
cd 08-2
uv run reverse.py     # 08-1 과제 답 — 재귀로 문자열 뒤집기
uv run hanoi.py       # 원반 3개 하노이 탑 → 7번
uv run moves.py       # 원반 수마다 옮기는 횟수 (2ⁿ − 1)
uv run fib.py         # 그냥 재귀 피보나치 + 불린 횟수 세기
uv run fib_memo.py    # 딕셔너리 메모이제이션
uv run fib_loop.py    # 반복문 피보나치
uv run fib_cache.py   # functools.cache
uv run speed.py       # 그냥 재귀 vs 메모 (시간은 컴퓨터마다 달라요)
uv run pytest -q      # test_fib.py 3개 + test_reverse.py 2개
```

`main.py`는 `uv init`이 만들어 준 첫 파일이에요.
