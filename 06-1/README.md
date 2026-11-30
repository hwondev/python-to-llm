# 06-1 · 1900년이 윤년? — 테스트 첫걸음 · 리스트 컴프리헨션 · assert · pytest

「파이썬부터 LLM까지」 06-1편 코드예요. 영상에 나온 파일은 이렇게 실행해요.

```bash
cd 06-1
uv run pick2.py      # 05단원 과제 답 — 두 글자 이름 다섯 개
uv run squares.py    # for + append와 리스트 컴프리헨션
uv run pytest        # test_leap.py의 테스트 세 개 (pytest는 uv add --dev pytest로 넣어 둠)
uv run pytest -v     # 테스트 이름과 PASSED를 한 줄씩
```

영상의 실패 장면은 `leap.py`의 `is_leap`를 잠깐 `return year % 4 == 0`으로 짧게 바꿔서 돌린 결과예요. 저장소의 `leap.py`는 원래 규칙 그대로예요.
`main.py`는 `uv init`이 만들어 준 첫 파일이에요.
