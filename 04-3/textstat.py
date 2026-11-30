# 04단원 결과물 · 글 통계 도구 — 문자열과 함수만으로
def count_if(text, test):
    """글자마다 test(글자)를 물어서, 참인 글자 수를 돌려줘요."""
    count = 0
    for ch in text:
        if test(ch):
            count += 1
    return count


def is_hangul(ch):
    """한글 음절(가~힣)이면 True"""
    return "가" <= ch <= "힣"


def count_words(text):
    """띄어쓰기로 나뉜 덩어리(어절) 수"""
    count = 0
    in_word = False
    for ch in text:
        if ch.isspace():
            in_word = False
        elif not in_word:
            count += 1
            in_word = True
    return count


def top_char(text, test):
    """test를 통과한 글자 중 가장 많이 나온 글자"""
    best = ""
    best_count = 0
    for ch in text:
        if test(ch) and text.count(ch) > best_count:
            best = ch
            best_count = text.count(ch)
    return best


text = input("글을 넣어 주세요: ")
print(f"전체 글자  {len(text)}")
print(f"공백 빼고  {count_if(text, lambda ch: not ch.isspace())}")
print(f"한글       {count_if(text, is_hangul)}")
print(f"영어       {count_if(text, lambda ch: ch.isascii() and ch.isalpha())}")
print(f"숫자       {count_if(text, str.isdigit)}")
print(f"어절       {count_words(text)}")
top = top_char(text, is_hangul)
print(f"가장 많은 한글  {top} ({text.count(top)}번)")
word = input("세어 볼 낱말: ")
print(f"{word}  {text.count(word)}번")
