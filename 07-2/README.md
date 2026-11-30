# 07-2 · 딕셔너리가 빠른 비밀 — hash() · 해시 표 직접 만들기 · 충돌 · 바뀌는 키

「파이썬부터 LLM까지」 07-2편 코드예요.

```bash
cd 07-2
uv run word_count.py   # 07-1 과제 답 — 낱말마다 횟수
uv run pytest -q       # test_word_count.py 2개
uv run speed.py        # 백만 개에서 찾기 — 리스트 vs 딕셔너리 (시간은 컴퓨터마다 달라요)
uv run mytable.py      # 칸 8개짜리 해시 표 — 서준 · 준서 충돌
```

`mytable.py`의 `my_hash`는 글자 번호를 더하기만 하는 연습용 해시예요. 진짜 딕셔너리는 파이썬에 들어 있는 `hash()`를 써요. `main.py`는 `uv init`이 만들어 준 첫 파일이에요.
