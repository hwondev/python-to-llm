# 05-2 · 05-1 과제 답 — 받침 따라 '아' · '야' 붙여 부르기
def has_batchim(ch):
    """받침이 있는 한글 음절이면 True"""
    if not ("가" <= ch <= "힣"):
        return False
    return (ord(ch) - 44032) % 28 != 0


names = ["서준", "하준", "도윤", "시우", "은우", "지호", "서윤", "하윤", "지아", "하은"]

calls = []
for name in names:
    if has_batchim(name[-1]):
        calls.append(name + "아")
    else:
        calls.append(name + "야")
print(calls)
