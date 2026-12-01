# 14-5 · 숫자 15%로 그림 한 장 — 저랭크 어림 · 그림 압축 · 조각 k개

「파이썬부터 LLM까지」 14-5편 코드예요. 14단원(고유값 · SVD · 저랭크)의 다섯 번째 편이에요.

```bash
cd 14-5
uv run hw.py               # 14-4 과제 답 — rank_for · diag(3, 2, 1) → 1 · 2 · 3개
uv run compress.py         # 조각 k = 1 · 5 · 10 · 20 · 40 → out/kN.png · 숫자 비율 · 남은 차이
uv run sv.py               # 그림 vs 무작위 점 — 특잇값 · 랭크 · 90% · 99% · 99.9%에 필요한 조각 수
uv run pytest -q           # test_hw.py 2개 + test_compress.py 3개
```

- `hw.py` — `rank_for(A, ratio=0.9)`: 특잇값 제곱을 앞에서부터 쌓은 비율(`np.cumsum`)이 처음으로 `ratio` 이상이 되는 자리(`np.argmax`) + 1.
- `picture.py` — `draw(h=240, w=320)`: 넘파이로 그린 흑백 그림(하늘 · 해 · 벽 · 지붕 · 창문 · 땅). 0이 검정, 1이 흰색이에요.
- `png.py` — `save_png(path, img)`: 표준 라이브러리 `zlib` · `struct`만으로 흑백 PNG 파일을 써요. 저장하기 전에 `np.clip`으로 0~1 밖의 값을 잘라요.
- `compress.py` — 특잇값이 큰 조각 `k`개만 더한 그림을 `out/` 폴더에 저장하고, 남긴 숫자 `k × (줄 + 칸 + 1)`의 비율과 남은 차이(`np.linalg.norm`)를 보여 줘요.
- `sv.py` — 구조가 있는 그림과 무작위 점(`default_rng(0)`)의 특잇값을 견줘요.
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

`out/` 폴더는 `compress.py`가 만들어요(저장소에는 넣지 않아요). 그림 도구 라이브러리는 쓰지 않았어요.
