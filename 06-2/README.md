# 06-2 · 에러는 아래에서부터 — Traceback 읽기 · try · except · raise

「파이썬부터 LLM까지」 06-2편 코드예요. 영상에 나온 파일은 이렇게 실행해요.

```bash
cd 06-2
uv run pytest test_batchim.py   # 06-1 과제 답 — 테스트 세 개
uv run avg.py        # 빈 리스트 평균 → ZeroDivisionError (일부러 나는 에러예요)
uv run avg2.py       # 부르는 쪽에서 try · except로 받기
uv run calc.py       # except 여러 개 · else
uv run ask.py        # 정수가 나올 때까지 다시 묻는 ask_int
uv run pytest -v     # test_stats.py의 pytest.raises까지 모두
```

영상의 DID NOT RAISE 장면은 `stats.py`의 `raise`를 잠깐 `return 0`으로 바꿔서 돌린 결과예요. 저장소의 `stats.py`는 원래대로예요.
`main.py`는 `uv init`이 만들어 준 첫 파일이에요.
