import math
from collections import Counter

from names import names

letters = sorted({name[0] for name in names})    # 첫 글자 24종류
front, back = names[:30], names[30:]             # 앞 30개로 배우고, 뒤 30개로 시험
seen = Counter(name[0] for name in front)


def avg_surprise(q, data):                       # 데이터 한 개당 평균 놀람
    if any(q[name[0]] == 0 for name in data):
        return math.inf
    return sum(math.log(1 / q[name[0]]) for name in data) / len(data)


counted = {c: seen[c] / len(front) for c in letters}                          # 센 비율
plus1 = {c: (seen[c] + 1) / (len(front) + len(letters)) for c in letters}     # 모든 글자에 1씩 더해요

if __name__ == "__main__":
    new = sorted({name[0] for name in back if seen[name[0]] == 0})
    print(f"뒤 30개에서 처음 보는 첫 글자 {len(new)}개: {' · '.join(new)}")
    print(f"센 비율    앞 30개 {avg_surprise(counted, front):.4f}  뒤 30개 {avg_surprise(counted, back)}")
    print(f"1씩 더하기  앞 30개 {avg_surprise(plus1, front):.4f}  뒤 30개 {avg_surprise(plus1, back):.4f}")
    print(f"고르게      log 24 = {math.log(len(letters)):.4f}")
