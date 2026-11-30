# 05-3 · 이름 60개로 만든 첫 언어 모델 — 글자 바이그램 이름 생성기 · 05단원 완성

「파이썬부터 LLM까지」 05-3편 코드예요. 영상에 나온 파일은 이렇게 실행해요.

```bash
cd 05-3
uv run table.py
uv run bigram.py
uv run python -i bigram.py   # 실행 뒤 대화창에서 chars · counts · show_next · make_name 들여다보기
```

같은 시드라도 파이썬 버전이 다르면 뽑히는 이름이 다를 수 있어요.
`main.py`는 `uv init`이 만들어 준 첫 파일이에요.
