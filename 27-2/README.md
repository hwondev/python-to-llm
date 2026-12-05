# 27-2 · 백워드 버튼 하나로 미분 끝 — 위상 정렬 · backward · 점 세 개 학습

「파이썬부터 LLM까지」 27-2편 코드예요. 27단원(자동 미분 엔진을 직접 만들기)의 두 번째 편이에요.

```bash
cd 27-2
uv run hw.py               # 27-1 과제 답 — 정답 12 → 12 · 4 · 16 · (a + b) × a → a.grad 9 · b.grad 2
uv run topo.py             # 위상 정렬 줄 x → w → xw → b → y → t → d → L과 거꾸로 줄
uv run auto.py             # L.backward() 두 번 → 24 · 8 · 32 그대로
uv run fit.py              # 점 세 개에 직선 맞추기 — 200걸음 뒤 w 2.493 · b 0.349
uv run pytest -q           # test_hw.py 2개 + test_backward.py 4개
```

- `value.py` — 27-1의 `Value`에 `name` 칸, `backward`(grad 지우기 → 끝을 1로 → 줄을 거꾸로 걸으며 back), `topo`(재귀로 부모를 먼저 세우는 위상 정렬 · `seen`으로 마디마다 한 번)를 더했어요.
- `topo.py` · `auto.py` · `fit.py` — 줄 세우기, 버튼 하나로 미분, 계산 → 전하기 → 움직이기 학습 고리예요.
- 나머지 파일은 27-1까지에서 가져왔어요. `main.py`는 `uv init`이 만들어 준 첫 파일이에요.
