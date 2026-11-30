# 07-1 · 33글자를 한 번에 세기 — 딕셔너리 · get · items · 튜플 키

「파이썬부터 LLM까지」 07-1편 코드예요.

```bash
cd 07-1
uv run count_char.py   # 06-3 과제 답 — 서 10 · 준 7
uv run pytest -q       # test_count_char.py 2개
uv run freq.py         # 딕셔너리로 모든 글자 세기 — 글자 33개
uv run pairs.py        # 튜플 키로 글자 짝 세기 — 짝 106종류
```

`bigram.py`는 06-3 파일 그대로예요 (이름 목록 `names`를 불러 쓰려고 넣었어요). `main.py`는 `uv init`이 만들어 준 첫 파일이에요.
