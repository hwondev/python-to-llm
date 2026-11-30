# 06-1 · 05단원 과제 답 — 두 글자 이름만 다섯 개 모으기 (위쪽은 05-3 bigram.py 그대로)
import random

# 흔한 두 글자 이름 60개 (강좌용으로 직접 고른 목록)
names = [
    "서준", "하준", "도윤", "시우", "은우", "지호", "예준", "유준", "수호", "이준",
    "주원", "지우", "선우", "서진", "연우", "도현", "건우", "우진", "민준", "현우",
    "지훈", "준우", "시윤", "이안", "서윤", "서아", "하윤", "지아", "하은", "아윤",
    "지안", "서연", "아린", "시아", "수아", "하린", "지유", "윤서", "지윤", "채원",
    "다은", "예린", "소윤", "민서", "수빈", "지민", "유나", "서하", "예은", "하율",
    "나은", "은서", "채은", "다인", "시은", "유진", "서현", "민지", "지원", "수민",
]

# 1. 글자 목록 — 0번 칸 "."은 이름의 시작과 끝 표시
chars = ["."]
for name in names:
    for ch in name:
        if ch not in chars:
            chars.append(ch)
n = len(chars)

# 2. 세기 — counts[a][b]: 글자 a 다음에 글자 b가 온 횟수
counts = []
for _ in range(n):
    counts.append([0] * n)
for name in names:
    word = "." + name + "."
    for a, b in zip(word, word[1:]):
        counts[chars.index(a)][chars.index(b)] += 1


# 확률 보기 — 글자 ch 다음에 무엇이 몇 번 왔나
def show_next(ch):
    row = counts[chars.index(ch)]
    total = sum(row)
    for j in range(n):
        if row[j] > 0:
            print(f"  {ch} → {chars[j]}  {row[j]}번 ({row[j] / total:.0%})")


# 3. 만들기 — 지금 글자 줄의 횟수를 무게로 다음 글자 뽑기
def make_name():
    out = ""
    i = 0
    while True:
        i = random.choices(range(n), weights=counts[i])[0]
        if i == 0:
            return out
        out += chars[i]


# 과제 답 — 몇 번 불러야 할지 모르니 while, 조건에는 리스트의 길이
random.seed(2026)
result = []
tries = 0
while len(result) < 5:
    name = make_name()
    tries += 1
    if len(name) == 2:
        result.append(name)
print(f"{tries}번 불러서 두 글자 이름 {len(result)}개")
print(result)
