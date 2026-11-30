# 08-3 · 폴더 속 폴더를 끝까지 — 재귀로 폴더 트리 · pathlib · 세기 · 찾기 · 08단원 완성

「파이썬부터 LLM까지」 08-3편 코드예요.

```bash
cd 08-3
uv run flatten.py     # 08-2 과제 답 — 재귀로 리스트 펴기
uv run tree1.py       # 들여쓰기로 찍는 첫 트리
uv run tree.py        # ├── └── │ 가지 선 폴더 트리 (08단원 결과물)
uv run count.py       # 파일 개수 · 전체 크기
uv run find.py        # .txt 파일 모두 찾기
uv run pytest -q      # test_flatten.py 2개 + test_tree.py 2개
```

`sample/`은 오늘 쓰는 연습용 폴더예요 (파일 7개). 이름이 점으로 시작하는 숨은 파일 · 폴더(.venv 등)는 건너뛰어요.
`main.py`는 `uv init`이 만들어 준 첫 파일이에요.
