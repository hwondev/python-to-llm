from bigram import model
from names import names
from score import avg_surprise, perplexity


def pp(table, data):                             # 퍼플렉서티 한 줄로
    return perplexity(avg_surprise(table, data))


if __name__ == "__main__":
    front, back = names[:30], names[30:]
    print("① 더하는 값 바꾸기 (앞 30개로 배우기)")
    for add in (1, 0.1):
        t = model(front, add=add)
        print(f"   {f'{add}씩':<5} 앞 30개 {pp(t, front):.2f}  뒤 30개 {pp(t, back):.2f}")
    print("② 배우는 이름 늘리기 (1씩 · 시험은 똑같이 마지막 15개)")
    for n in (30, 45):
        print(f"   앞 {n}개로 배우기  마지막 15개 {pp(model(names[:n], add=1), names[45:]):.2f}")
