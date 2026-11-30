# 06-3 · 에러 없이 틀린 답 잡기 — print · pdb · __name__ · 이름 생성기 테스트

「파이썬부터 LLM까지」 06-3편 코드예요. 06단원 결과물인 바이그램 이름 생성기 테스트(test_bigram.py)가 들어 있어요.

```bash
cd 06-3
uv run range.py      # 06-2 과제 답 — 범위까지 확인하는 ask_range
uv run biggest.py    # 버그 1 (고친 뒤) — 8 · -3
uv run count_b.py    # 버그 2 (고친 뒤) — 1 · 1
uv run whoami.py     # __name__ 보기 — 직접 실행하면 __main__
uv run pytest -v     # test_bigram.py 4개 + test_bugs.py 2개
```

영상의 버그 장면은 고치기 전 모습이에요. `biggest.py`는 `best = 0`, `count_b.py`는 `has_batchim` 대신 `(ord(ch) - 44032) % 28 != 0`만 확인하던 코드였어요. pdb 장면은 `count_b.py`의 `if` 바로 위에 `breakpoint()`를 잠깐 넣고 돌린 결과예요.
`batchim.py`는 05-1 파일에, `bigram.py`는 05-3 파일에 `if __name__ == "__main__":`만 더한 거예요. `main.py`는 `uv init`이 만들어 준 첫 파일이에요.
