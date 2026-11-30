# 07-3 · 문장 20개로 새 문장 짓기 — 낱말 바이그램 문장 생성기 · 07단원 완성

「파이썬부터 LLM까지」 07-3편 코드예요.

```bash
cd 07-3
uv run word_pairs.py   # 07-2 과제 답 — 낱말 짝 세기
uv run wordgram.py     # 문장 20개로 낱말 짝을 세고 새 문장 8개 짓기 (시드 2027)
uv run vocab.py        # 낱말 → 번호 사전
uv run pytest -q       # test_word_pairs.py · test_wordgram.py 4개
```

`sentences.py`의 문장 20개는 강좌용으로 직접 쓴 거예요. 같은 시드라도 파이썬 버전이 다르면 뽑히는 문장이 달라질 수 있어요. `main.py`는 `uv init`이 만들어 준 첫 파일이에요.
