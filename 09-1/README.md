# 09-1 · 나만의 자료형 만들기 — 클래스 · __init__ · self · 메서드로 Vector 만들기 · 09단원 시작

「파이썬부터 LLM까지」 09-1편 코드예요.

```bash
cd 09-1
uv run deepest.py     # 08단원 과제 답 — 폴더가 몇 겹인지 재귀로 세기 (sample → 3)
uv run deepest_if.py  # 같은 답을 max 없이 — 가장 큰 값을 변수에 적어 두기
uv run tuple_way.py   # 클래스 없이 튜플과 함수로 적은 벡터
uv run empty.py       # class Vector: pass — 속성을 손으로 넣기
uv run vector.py      # 오늘의 결과물 — __init__ · length · plus · scaled · text
uv run me.py          # 첫 칸 이름을 self 대신 me로 (관례만 다를 뿐 동작은 같아요)
uv run noself.py      # 메서드에서 self를 빼먹으면 → TypeError
uv run forgot.py      # __init__에서 self.를 빼먹으면 → AttributeError
uv run pytest -q      # test_deepest.py 2개 + test_vector.py 3개
```

`sample/`은 08-3에서 쓴 연습용 폴더예요 (과제 답 확인용).
`main.py`는 `uv init`이 만들어 준 첫 파일이에요.
