# 17-5 · 단어만 세서 스팸을 걸러요 — 나이브 베이즈 분류기 · 라플라스 스무딩

「파이썬부터 LLM까지」 17-5편 코드예요. 17단원(확률 ① 확률변수 · 기댓값 · 베이즈)의 마지막 편이에요.

```bash
cd 17-5
uv run hw.py               # 17-4 과제 답 — 기저율 1/1000 → 11/566 · 두 번 양성 363/1288 · 주머니 A 3/4
uv run naive.py            # 사전 확률 · 단어 수 · P(무료 | 스팸) = 4/39 같은 가능도
uv run spam.py             # 처음 보는 메일 4통 → 맞힌 메일 4/4
uv run pytest -q           # test_hw.py 2개 + test_naive.py 3개
```

- `dice.py` — 17-1편에서 그대로 가져왔어요(시드 0 생성기 `rng`).
- `bayes.py` — 17-4편에서 그대로 가져왔어요(`posterior`).
- `hw.py` — 17-4 과제 답. `screen(n, rate)`는 17-4 `count.py`의 `screen`에 기저율 `rate`를 넣은 거예요.
- `mails.py` — 연습용으로 직접 만든 메일. 학습용 `train` 8통 · 시험용 `test` 4통.
- `naive.py` — `prior`(정답별 사전 확률) · `counts`(정답별 `Counter`) · `vocab` · `like(word, c)`(횟수 + 1 스무딩) · `classify(text)`.
- `spam.py` — 시험 메일을 `classify`에 넣어 P(스팸)이 0.5보다 크면 스팸으로 고르고, 맞힌 개수를 세요.
- `test_naive.py` — 정답마다 가능도의 합 1 · 무료 쿠폰은 스팸 · 처음 보는 단어만 있으면 사전 확률 1/2 그대로.
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

정답이 정해지면 단어끼리 독립이라는 단순한(나이브) 가정으로 가능도를 그냥 곱해요. 진짜 메일처럼 단어가 많으면 `math.log`로 로그를 더해요.
