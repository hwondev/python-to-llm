# 07단원 결과물 — 낱말 바이그램 문장 생성기
import random
from sentences import lines

# 1. 세기 — nexts[a][b]: 낱말 a 다음에 낱말 b가 온 횟수 ("."은 문장의 시작과 끝)
nexts = {}
for line in lines:
    words = ["."] + line.split() + ["."]
    for a, b in zip(words, words[1:]):
        if a not in nexts:
            nexts[a] = {}
        nexts[a][b] = nexts[a].get(b, 0) + 1


# 2. 뽑기 — 다음 낱말을 횟수만큼 무게를 줘서
def next_word(word):
    table = nexts[word]
    return random.choices(list(table.keys()), weights=list(table.values()))[0]


# 3. 만들기 — "."에서 시작해 "."이 나오거나 max_words개가 모일 때까지
def make_sentence(max_words=10):
    out = []
    word = next_word(".")
    while word != ".":
        out.append(word)
        if len(out) == max_words:
            break
        word = next_word(word)
    return " ".join(out)


if __name__ == "__main__":
    random.seed(2027)
    print(f"문장 {len(lines)}개 · 낱말 {len(nexts) - 1}개")
    print(nexts["나는"])
    for _ in range(8):
        sentence = make_sentence()
        if sentence in lines:
            print(sentence, "(있던 문장)")
        else:
            print(sentence, "(새 문장)")
