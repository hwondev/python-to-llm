# 파이썬부터 LLM까지 — 편별 코드

유튜브 채널 **AI코더**의 강좌 「🐍 파이썬부터 LLM까지 — AI 개발자 되기」에서 쓰는 코드예요. 편마다 폴더 하나이고, 영상 속 화면 코드는 이 파일들을 그대로 보여 줘요.

- 채널: https://www.youtube.com/channel/UCp-5TJnwr1JWpp0HnBQCyZw
- 새 편: 매주 월 · 목 · 금 10:00

## 실행하기

영상과 같은 환경은 [uv](https://docs.astral.sh/uv/) 0.13.10 · Python 3.12예요. 설치는 01-1편에서 같이 해요.

```bash
git clone https://github.com/hwondev/python-to-llm.git
cd python-to-llm/03-4
uv run sqrt.py
```

## 편 목록

| 편 | 제목 | 파일 |
|---|---|---|
| [01-1](01-1/) | 코딩 처음이어도 OK — 파이썬 설치와 첫 실행 (uv · Python 3.12) | hello.py |
| [01-2](01-2/) | 25를 넣었는데 252525…? 파이썬 값 · 변수 · 타입과 input 함정 (섭씨 → 화씨) | hello.py · temp.py |
| [01-3](01-3/) | 파이썬 속을 열어 보면 — dis로 바이트코드 보기 · f-string · 단위 변환기 완성 | convert.py · f2c.py |
| [02-1](02-1/) | 컴퓨터에게 판단시키기 — 비교 · 참과 거짓 · and · or · not · if · elif | convert.py · even.py · grade.py · grade_bad.py · grade_ifs.py · judge.py · name.py · ride.py · ride_and.py |
| [02-2](02-2/) | 맞힐 때까지 반복하기 — while · break · continue · 콜라츠 | collatz.py · count.py · double.py · guess2.py · leap.py · leap2.py · total.py |
| [02-3](02-3/) | 숫자 맞히기 완성 — for · range · random · 기회는 왜 7번? | collatz.py · dice.py · guess.py · guess_cont.py · gugu.py · prime.py · sum100.py · sum_for.py |
| [03-1](03-1/) | 한글은 몇 글자일까? — 문자열 인덱스 · 슬라이스 · 추측하고 확인하기 | cube.py · guess.py · hangul.py |
| [03-2](03-2/) | 0.1 + 0.2는 왜 0.3이 아닐까? — 이진수 · 실수 64비트 속 | bits.py · chosung.py · fracbin.py · tobin.py |
| [03-3](03-3/) | √54321, 5억 번 vs 31번 — 근사 · 이분 탐색 · 실수의 벽 | approx.py · bisect.py · frombin.py · sqrt_bisect.py |
| [03-4](03-4/) | √2, 39번 vs 5번 — 뉴턴법 · 03단원 제곱근 계산기 완성 | guesser.py · newton.py · sqrt.py |
| [04-1](04-1/) | 복사한 30줄, 다른 건 5줄 — 함수 def · return · None · docstring | cbrt.py · roots.py |
| [04-2](04-2/) | 같은 x, 값이 둘? — 스코프 · LEGB · 기본값 · 키워드 인자 | charcount.py · leap.py · roots2.py · scope.py |
| [04-3](04-3/) | 함수를 값처럼 넘기기 — lambda · 함수를 돌려주는 함수 · 04단원 글 통계 도구 완성 | between.py · passfn.py · solve.py · textstat.py |
| [05-1](05-1/) | return 한 번에 값 셋 — 튜플 · 리스트 · 바꿀 수 있는 것과 없는 것 | batchim.py · names.py · split.py |
| [05-2](05-2/) | b에 붙였는데 a가 바뀌었다? — 가변성 · aliasing · 얕은 복사 · 깊은 복사 | bag.py · calls.py · grow.py · table.py |
| [05-3](05-3/) | 이름 60개로 만든 첫 언어 모델 — 글자 바이그램 이름 생성기 · 05단원 완성 | bigram.py · table.py |
| [06-1](06-1/) | 1900년이 윤년? — 테스트 첫걸음 · 리스트 컴프리헨션 · assert · pytest | pick2.py · squares.py · leap.py · test_leap.py |
| [06-2](06-2/) | 에러는 아래에서부터 — Traceback 읽기 · try · except · raise | avg.py · avg2.py · calc.py · ask.py · stats.py · test_stats.py |
| [06-3](06-3/) | 에러 없이 틀린 답 잡기 — print · pdb · __name__ · 이름 생성기 테스트 | range.py · biggest.py · count_b.py · whoami.py · bigram.py · test_bigram.py · test_bugs.py |
| [07-1](07-1/) | 33글자를 한 번에 세기 — 딕셔너리 · get · items · 튜플 키 | count_char.py · test_count_char.py · freq.py · pairs.py |
| [07-2](07-2/) | 딕셔너리가 빠른 비밀 — hash() · 해시 표 직접 만들기 · 충돌 · 바뀌는 키 | word_count.py · test_word_count.py · speed.py · mytable.py |
| [07-3](07-3/) | 문장 20개로 새 문장 짓기 — 낱말 바이그램 문장 생성기 · 07단원 완성 | word_pairs.py · sentences.py · wordgram.py · vocab.py · 테스트 2개 |
| [08-1](08-1/) | 자기를 부르는 함수 — 재귀 · 바닥 조건 · 콜 스택 · RecursionError | countdown.py · fact.py · trace.py · stack.py · forever.py · total.py · nested.py · test_recur.py |
| [08-2](08-2/) | 같은 계산을 7,873배 빠르게 — 하노이 탑 · 피보나치 · 메모이제이션 · cache | reverse.py · hanoi.py · moves.py · fib.py · fib_memo.py · fib_loop.py · fib_cache.py · speed.py · 테스트 2개 |
| [08-3](08-3/) | 폴더 속 폴더를 끝까지 — 재귀로 폴더 트리 · pathlib · 세기 · 찾기 · 08단원 완성 | flatten.py · tree1.py · tree.py · count.py · find.py · sample 폴더 · 테스트 2개 |
| [09-1](09-1/) | 나만의 자료형 만들기 — 클래스 · __init__ · self · 메서드로 Vector 만들기 · 09단원 시작 | deepest.py · deepest_if.py · tuple_way.py · empty.py · vector.py · me.py · noself.py · forgot.py · 테스트 5개 |
| [09-2](09-2/) | 기호에 숨은 메서드 — 매직 메서드로 + · * · @ · == 붙이기 · 몇 칸이든 Vector · dataclass | vec2.py · vector.py · no_rmul.py · point.py · 테스트 4개 |
| [09-3](09-3/) | 같은 코드는 한 번만 — 상속으로 신경망 층 만들기 · super() · ReLU · Chain | vector.py · before.py · layers.py · nosuper.py · 테스트 5개 |
| [09-4](09-4/) | 직선 너머의 문제 XOR — 행렬 · M @ v · 전치 · Linear 층 · 09단원 완성 | matrix.py · layers.py · xor.py · 테스트 6개 |
| [10-1](10-1/) | 두 배 크면 일곱 배 느려요 — perf_counter · timeit으로 행렬 곱 시간 재기 · 10단원 시작 | stopwatch.py · best.py · matmul_time.py · 테스트 3개 |
| [10-2](10-2/) | 백만 개에서 스무 걸음 — 빅오 · O(n²) · 리스트 vs 딕셔너리 · 이진 탐색 O(log n) | search.py · dup.py · steps_table.py · dup_time.py · 테스트 3개 |
| [10-3](10-3/) | 같은 정렬, 다른 빅오 — 선택 정렬 O(n²) · 병합 정렬 O(n log n) · sorted는 왜 빠를까 | selection.py · merge.py · sort_time.py · 테스트 5개 |
| [10-4](10-4/) | 시간이 새는 곳 찾기 — cProfile 프로파일러 · 측정표 완성 · 왜 NumPy일까 · 1부 마무리 | insertion.py · profile_mm.py · profile_sort.py · fast.py · 테스트 5개 |
| [11-1](11-1/) | 같은 덧셈, 아흔여섯 배 — NumPy 첫 배열 · 칸마다 계산 · dtype · 메모리 한 줄 | merge_fast.py · mem.py · speed.py · 테스트 5개 |
| [11-2](11-2/) | 에러 없이 틀린 답 — NumPy dtype · 정수 넘침 · float32 · astype · reshape · strides | sumsq.py · overflow.py · sizes.py · 테스트 5개 |
| [11-3](11-3/) | 자르기만 했는데 원본이 바뀌어요 — NumPy 뷰와 복사 · shares_memory · 전치 .T · 팬시 인덱싱 · copy | brighten.py · slice_time.py · t_time.py · 테스트 6개 |
| [11-4](11-4/) | 네 칸은 되고 세 칸은 안 돼요 — NumPy 브로드캐스팅 · 규칙 · None · keepdims · 배치 Linear | flip.py · batch_time.py · 테스트 6개 |
| [11-5](11-5/) | 같은 행렬 곱, 이천팔백 배 — 리스트 vs NumPy · BLAS · float32 · 크기별 측정 · 11단원 마무리 | rows.py · mm_compare.py · big.py · sizes.py · 테스트 4개 |
| [12-1](12-1/) | 하나의 행렬 곱, 네 가지 얼굴 — 행 그림 · 열 그림 · 내적 · 바깥곱 · 12단원 선형대수 시작 | colsum.py · faces.py · faces_time.py · 테스트 6개 |
| [12-2](12-2/) | 못 찾은 걸까, 없는 걸까 — 연립방정식의 그림 · 답 하나 · 없음 · 끝없이 · np.linalg.solve | brute.py · cases.py · grow.py · 테스트 4개 |
| [12-3](12-3/) | 줄 하나 안 바꿨더니 — 소거를 직접 · 피벗 · 뒤로 대입 · 줄 바꾸기 · n³ | classify.py · elim.py · naive.py · swap.py · count.py · 테스트 5개 |
| [12-4](12-4/) | 역행렬로 풀면 어긋나요 — A = LU · 역행렬 · inv vs solve · 12단원 마무리 | lu.py · many_b.py · inv_vs_solve.py · 테스트 4개 |
| [13-1](13-1/) | 닿는 b, 닿지 않는 b — 열공간 · 영공간 · 랭크 · 13단원 시작 | many.py · rank.py · reach.py · 테스트 5개 |
| [13-2](13-2/) | 같은 숫자, 두 번의 직각 — 네 부분공간 · 직교 · 왼쪽 영공간 · rref | orth.py · null.py · spaces.py · 테스트 4개 |
| [13-3](13-3/) | 닿지 않으면, 그림자로 — 사영 · 정규방정식 · 가장 가까운 점 | proj.py · line.py · plane.py · 테스트 5개 |
| [13-4](13-4/) | 점 세 개, 직선 하나 — 최소제곱 · 직선 맞추기 · 곡선 맞추기 | fit.py · three.py · noisy.py · curve.py · 테스트 5개 |
| [13-5](13-5/) | 직각으로 세우면, 흔들리지 않아요 — 그람 슈미트 · QR · 13단원 마무리 | gs.py · ortho.py · stable.py · 테스트 4개 |
| [14-1](14-1/) | 방향이 그대로인 벡터 — 고유값 · 고유벡터 · eig와 eigh · 14단원 시작 | stay.py · eig.py · powers.py · 테스트 5개 |
| [14-2](14-2/) | 곱하기만 되풀이했더니 — 거듭제곱법 · 수렴 빠르기 · 페이지 순위 | pm.py · speed.py · rank.py · big.py · 테스트 5개 |
| [14-3](14-3/) | 고유값만 거듭제곱하면 — 대각화 · 대칭 행렬 · 피보나치 | diag.py · powers.py · sym.py · fib.py · 테스트 4개 |
| [14-4](14-4/) | 원이 타원이 될 때 — 특잇값 분해 SVD · U Σ Vᵀ · 조각으로 더하기 | ellipse.py · svd.py · shapes.py · pieces.py · 테스트 5개 |
| [14-5](14-5/) | 숫자 15%로 그림 한 장 — 저랭크 어림 · 그림 압축 · 조각 k개 | picture.py · png.py · compress.py · sv.py · 테스트 5개 |
| [14-6](14-6/) | 단어 여덟 개, 지도 한 장 — 주성분 분석 PCA · 평균 빼고 SVD · 단어 지도 | words.py · pca.py · wordmap.py · 테스트 5개 |
| [15-1](15-1/) | 간격을 줄이면 순간이 보여요 — 미분 · 변화율 · 전진 차분 | speed.py · diff.py · check.py · error.py · 테스트 5개 |
| [15-2](15-2/) | 앞뒤로 재면 오차가 백 배 줄어요 — 테일러 급수 · 중심 차분 · 오차의 차수 | taylor.py · sine.py · order.py · 테스트 5개 |
| [15-3](15-3/) | 기울기는 곱하면 돼요 — 연쇄 법칙 · 합성 함수 · 뒤에서부터 곱하기 | chain.py · layers.py · 테스트 5개 |
| [15-4](15-4/) | 걸음이 너무 작아도 틀려요 — 수치 미분기 · 반올림 오차 · 가장 좋은 걸음 | sweep.py · graph.py · deriv.py · 테스트 5개 |
| [16-1](16-1/) | 기울기가 방향마다 달라요 — 편미분 · 그래디언트 · 한 변수씩 미분하기 | partial.py · grad.py · 테스트 5개 |
| [16-2](16-2/) | 가장 가파른 길은 하나예요 — 방향 미분 · 그래디언트의 방향 · 등고선 | direction.py · steep.py · contour.py · 테스트 5개 |
| [16-3](16-3/) | 출력이 여러 개면 행렬이 돼요 — 야코비안 · 선형 근사 · 연쇄 법칙 | jacobian.py · linear.py · chain.py · 테스트 5개 |
| [16-4](16-4/) | 공식으로 한 번에 미분해요 — 행렬 미분 공식 · 수치 미분으로 확인하기 | formulas.py · check.py · lsq.py · 테스트 5개 |
| [16-5](16-5/) | 틀린 공식은 숫자가 잡아내요 — 소프트맥스 · 교차 엔트로피 · 그래디언트 확인 도구 | softmax.py · loss.py · gradcheck.py · 테스트 5개 |
| [17-1](17-1/) | 확률을 던져서 재요 — 표본공간 · 사건 · 상대도수 · 난수 생성기 | dice.py · events.py · two_dice.py · 테스트 5개 |
| [17-2](17-2/) | 알고 나면, 확률이 바뀌어요 — 조건부 확률 · 곱셈 법칙 · 독립 | cond.py · draw.py · indep.py · 테스트 5개 |
| [17-3](17-3/) | 오래 하면 평균은 여기로 가요 — 확률변수 · 기댓값 · 분산 | rv.py · expect.py · var.py · game.py · 테스트 5개 |
| [17-4](17-4/) | 양성인데 병일 확률은 1/6 — 베이즈 정리 · 사전 · 가능도 · 사후 | bayes.py · count.py · update.py · 테스트 5개 |
| [17-5](17-5/) | 단어만 세서 스팸을 걸러요 — 나이브 베이즈 분류기 · 라플라스 스무딩 | mails.py · naive.py · spam.py · 테스트 5개 |
| [18-1](18-1/) | 열 배 정확하려면 백 배 던져요 — 큰 수의 법칙 · 평균의 흔들림 σ/√n | lln.py · spread.py · why.py · sixes.py · 테스트 4개 |
| [18-2](18-2/) | 평균을 모으면 종 모양이 돼요 — 중심극한정리 · 정규분포 · 68 · 95 · 99.7 | bars.py · clt.py · skew.py · within.py · 테스트 4개 |
| [18-3](18-3/) | 백 번 중 95번 잡는 범위 — 신뢰구간 · 표준오차 · 평균 ± 2 s/√n | ci.py · one.py · many.py · cover.py · 테스트 4개 |
| [18-4](18-4/) | 더 좋은 모델이 세 번에 한 번 못 이겨요 — 두 방법 비교 도구 · 차이 ± 신뢰구간 | compare.py · luck.py · grow.py · same.py · 테스트 4개 |
| [19-1](19-1/) | 앞면 7번이면 p는 0.7 — 최대우도 · 로그 가능도 · 손실 | like.py · grid.py · big.py · nll.py · first.py · 테스트 4개 |
| [19-2](19-2/) | 손실의 바닥이 곧 엔트로피 — 놀람 · 내트와 비트 · 맞히기 어려운 정도 | surprise.py · entropy.py · floor.py · sim.py · 테스트 4개 |
| [19-3](19-3/) | 지난 편 손실의 진짜 이름 — 교차 엔트로피 · 데이터로 재기 · 확률 0의 함정 | cross.py · loss.py · mean.py · zero.py · 테스트 4개 |
| [19-4](19-4/) | 틀린 믿음의 벌점 — KL 발산 · 두 방향 · 학습은 KL 줄이기 | kl.py · both.py · learn.py · 테스트 4개 |
| [19-5](19-5/) | 이름 모델 채점표 — 평균 놀람 · 퍼플렉서티 · 처음 보는 이름으로 재기 | bigram.py · score.py · split.py · 테스트 4개 |
| [20-1](20-1/) | 학습률 1.1이면 바닥을 넘어 튀어 나가요 — 경사 하강 · 학습률의 한계 · 골짜기 두 개 | gd.py · rate.py · curve.py · valleys.py · 테스트 4개 |
| [20-2](20-2/) | 학습률 0.11이면 y가 237로 튀어요 — 두 방향 그릇 · 고유값으로 한계 · 조건수 | bowl2.py · rate2.py · eig.py · steps.py · 테스트 4개 |
| [20-3](20-3/) | 경사 하강 461걸음 → 모멘텀 60걸음 — 속도를 남기는 경사 하강 · beta 고르기 | momentum.py · beta.py · race.py · 테스트 4개 |
| [20-4](20-4/) | 점 10개씩만 보고 직선 맞추기 — 확률적 경사 하강 · 묶음 크기 · 어림의 흔들림 | line.py · sgd.py · noise.py · batch.py · 테스트 4개 |
| [20-5](20-5/) | Adam을 직접 만들어요 — 조건수 1000에서도 158걸음 · 방향마다 걸음 크기 · 20단원 정리 | adam.py · race.py · 테스트 4개 |
| [21-1](21-1/) | 표 데이터를 직접 다뤄요 — CSV 읽기 · 열마다 배열 · 빈칸 nan · 줄 고르기 | make_cafe.py · table.py · cafe.py · 테스트 5개 |
| [21-2](21-2/) | 묶고 합치기를 직접 — group · join · 합 vs 평균 · 두 달 매출 | table.py(group · join) · sales.py · 테스트 5개 |
| [21-3](21-3/) | 시험 오차 0.00잔의 함정 — 빈칸 빼기 · 채우기 · 데이터 누수 | fill.py(fill_mean · fill_by) · leak.py(fit · rmse) · 테스트 5개 |
| [21-4](21-4/) | 두 달 기록을 리포트 한 장으로 — 기온 구간 · 한 도마다 · 특징 X와 타깃 y | report.py · xy.py · 테스트 5개 |
| [22-1](22-1/) | 특징 둘로 숨긴 규칙 다시 찾기 — 다중 선형 회귀 · 1 열 붙이기 · 기울기 읽기 | linreg.py · compare.py · 테스트 5개 |
| [22-2](22-2/) | 만 걸음 vs 백 걸음 — 경사 하강으로 회귀 · 조건수 · 특징 표준화 | gdreg.py · bowl.py · scale.py · 테스트 5개 |
| [22-3](22-3/) | 한 번 시험은 운, 다섯 번이면 실력 — 잔차 · 결정 계수 · 교차 검증 | resid.py · score.py · cv.py · 테스트 6개 |
| [22-4](22-4/) | 바쁜 날일 확률은 몇 %? — 로지스틱 회귀 · 시그모이드 · 로그 손실 | logit.py · busy.py · days.py · 테스트 6개 |
| [22-5](22-5/) | 모델을 갈아 끼우는 두 이름 — fit · predict · 모델 클래스 · 파이프 | models.py · evaluate.py · 테스트 6개 |
| [23-1](23-1/) | 열흘만 외운 곡선 — 과적합 · 배운 오차와 시험 오차 · 배우기 · 검증 · 테스트 | poly.py · overfit.py · more.py · split.py · 테스트 5개 |
| [23-2](23-2/) | 벌점으로 누른 곡선 — 정규화 · 리지 회귀 · 람다 · 과적합과 과소적합 | ridge.py · shrink.py · 테스트 5개 |
| [23-3](23-3/) | 검증 날 따라 바뀌는 차수 — 교차 검증 · 표준오차 · 한 표준오차 규칙 | windows.py · cvpick.py · lam.py · 테스트 6개 |
| [23-4](23-4/) | 정확도 78%의 함정 — 정밀도 · 재현율 · TP FP FN TN · 기준 바꾸기 | cvpred.py · pr.py · busy.py · cut.py · 테스트 6개 |
| [23-5](23-5/) | 기준 없이 모델 견주기 — ROC 곡선 · TPR FPR · 곡선 아래 넓이 AUC | roc.py · curve.py · features.py · 테스트 5개 |
| [24-1](24-1/) | 가장 비슷한 다섯 날 — k-최근접 이웃 · 거리 · 표준화 · k 고르기 | knn.py · nearest.py · choose_k.py · 테스트 5개 |
| [24-2](24-2/) | 좋은 질문 재기 — 결정 트리 ① · 엔트로피 · 정보 이득 · 자르는 자리 | impurity.py · question.py · stump.py · 테스트 5개 |
| [24-3](24-3/) | 질문을 거듭하면 — 결정 트리 ② · 재귀로 키우기 · 깊이 · 과적합 | tree.py · grow.py · depth.py · 테스트 5개 |
| [24-4](24-4/) | 나무 여럿의 평균 — 랜덤 포레스트 · 부트스트랩 · 배깅 | forest.py · shake.py · many.py · 테스트 5개 |
| [24-5](24-5/) | 틀린 날에 무게를 — 부스팅 · 무게 · 목소리 · 24단원 정리 | boost.py · rounds.py · steps.py · unit.py · 테스트 5개 |
| [25-1](25-1/) | 가장 넓은 길 — 마진 · 서포트 벡터 · SVM의 첫 생각 | street.py · jitter.py · margin.py · widest.py · 테스트 5개 |
| [25-2](25-2/) | 라그랑주 승수 — 가장 넓은 길을 식으로 풀기 · SVM 둘째 | lagrange.py · two.py · kkt.py · 테스트 5개 |
| [25-3](25-3/) | 커널 트릭 — 직선으로 못 가르는 데이터 가르기 · SVM 셋째 | lift.py · kernel.py · ksvm.py · ring.py · 테스트 5개 |
| [25-4](25-4/) | 분류 경계 지도 그리기 — 이차 커널 · 가우스 커널 · SVM 넷째 | grid.py · shapes.py · kernels.py · gamma.py · 테스트 5개 |
| [26-1](26-1/) | 정답 없이 묶기 — k-means를 넘파이로 · 붙이기와 옮기기 | customers.py · look.py · kmeans.py · steps.py · groups.py · 테스트 5개 |
| [26-2](26-2/) | k는 몇 개? 시작점이 답을 바꿔요 — 팔꿈치 방법 · 여러 번 돌리기 | elbow.py · shop2.py · seeds.py · start.py · restart.py · 테스트 5개 |
| [26-3](26-3/) | 18분 손님은 어느 무리? 부드럽게 묶는 EM — 책임 · 가우스 혼합 | stay.py · bars.py · hard.py · em.py · fit.py · soft.py · shrink.py · 테스트 6개 |
| [26-4](26-4/) | 후기 12개, 왜 긴 글끼리 묶였을까? TF-IDF로 주제대로 묶기 — 낱말 주머니 · 코사인 | docs.py · text.py · bag.py · raw.py · weigh.py · topics.py · newdoc.py · 테스트 6개 |
| [27-1](27-1/) | 미분을 거꾸로 전하면 24가 나와요 — 계산 그래프 · 연쇄 법칙 · 역전파 첫걸음 | value.py · graph.py · nudge.py · chain.py · order.py · 테스트 6개 |
| [27-2](27-2/) | 백워드 버튼 하나로 미분 끝 — 위상 정렬 · backward · 점 세 개 학습 | value.py(topo · backward) · topo.py · auto.py · fit.py · 테스트 6개 |
| [27-3](27-3/) | 숫자와 섞고 거듭제곱 · 나누기 · tanh까지 — 계산 늘리기 · grad 검사 | value.py(wrap · __radd__ · __pow__ · __truediv__ · tanh) · mix.py · power.py · tanh.py · neuron.py · check.py · short.py · 테스트 6개 |
| [27-4](27-4/) | 뉴런 하나에서 신경망까지 — Neuron · Layer · MLP · 네 점 학습 | nn.py(Neuron · Layer · MLP) · value.py(+ exp) · one.py · layer.py · mlp.py · train.py · 테스트 6개 |

## 라이선스

코드는 [MIT License](LICENSE)로 자유롭게 쓰셔도 돼요.

※ MIT · MIT OpenCourseWare와 관계없는 독립 강좌예요. 공개 강의의 주제 순서만 참고했고 설명 · 그림 · 코드는 새로 만들었어요.
