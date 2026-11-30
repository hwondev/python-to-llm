# 05-1 · 값 셋을 한 번에 돌려주기 — 튜플
CHO = "ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ"
JUNG = "ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ"
JONG = " ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ"  # 첫 칸(빈칸)은 받침 없음


def split_syllable(ch):
    """한글 음절 하나를 (초성, 중성, 종성) 튜플로 돌려줘요."""
    n = ord(ch) - 44032
    rest, jong = divmod(n, 28)
    cho, jung = divmod(rest, 21)
    return CHO[cho], JUNG[jung], JONG[jong]


for ch in "파이썬":
    print(ch, split_syllable(ch))

cho, jung, jong = split_syllable("값")
print("초성", cho, "· 중성", jung, "· 종성", jong)
