# 19-2 · 손실의 바닥이 곧 엔트로피 — 놀람 · 내트와 비트 · 맞히기 어려운 정도

「파이썬부터 LLM까지」 19-2편 코드예요. 19단원(언어 모델의 목표 — 최대우도 · 엔트로피 · KL)의 두 번째 편이에요.

```bash
cd 19-2
uv run hw.py               # 19-1 과제 답 — 앞면 5 / 20 · 이름 끝 글자
uv run surprise.py         # 놀람 = log(1 / p)
uv run entropy.py          # 엔트로피 = 놀람의 평균 · 동전 · 주사위
uv run floor.py            # 19-1 손실 바닥 = 엔트로피
uv run sim.py              # 100,000번 던져 평균 놀람 → 엔트로피
uv run pytest -q           # test_hw.py 2개 + test_entropy.py 2개
```

- `names.py` — 05-3편 bigram.py의 이름 60개.
- `dice.py` — 시드 0 난수(`rng`) — sim.py가 써요.
- `hw.py` — 19-1 과제 답. 최대우도 0.25 = 5 / 20, 끝 글자 22종류 센 비율 −169.6 vs 고르게 −185.5.
- `surprise.py` — `surprise(p)`: 확률이 낮을수록 커지는 놀람.
- `entropy.py` — `entropy(probs)`: 놀람에 확률을 곱해 더한 평균. 0인 확률은 빼요.
- `floor.py` — 동전 손실 바닥 0.6109와 첫 글자 2.9154가 엔트로피와 같은지 확인해요.
- `sim.py` — 앞면 확률 0.7 동전 100,000번의 누적 평균 놀람.
- `test_entropy.py` — 공정한 동전 = log 2 · 한쪽만 나오면 0 · 여섯 가지 중 고르게가 가장 커요.
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

엔트로피는 데이터가 얼마나 맞히기 어려운지를 재요. 최대우도로 맞춘 모델의 손실은 그 밑으로 내려가지 않아요.
