# 06-2 · 에러 종류마다 다르게 — except 여러 개 · else
def divide(a_text, b_text):
    try:
        a = int(a_text)
        b = int(b_text)
        result = a / b
    except ValueError:
        return "정수만 넣어 주세요"
    except ZeroDivisionError:
        return "0으로는 나눌 수 없어요"
    else:
        return f"{a} ÷ {b} = {result}"


print(divide("10", "4"))
print(divide("10", "영"))
print(divide("10", "0"))
