from bigram import chars, model
from names import names
from score import avg_surprise, perplexity

front, back = names[:30], names[30:]             # 앞 30개로 배우고, 뒤 30개로 시험 (19-3)


def show(label, table):
    a, b = avg_surprise(table, front), avg_surprise(table, back)
    pb = f"{perplexity(b):.2f}" if b != float("inf") else "inf"
    print(f"{label:<6} 앞 30개 {a:.4f} ({perplexity(a):.2f})  뒤 30개 {b:.4f} ({pb})")


if __name__ == "__main__":
    show("센 비율", model(front))
    show("1씩 더하기", model(front, add=1))
    n = len(chars)
    show("고르게", [[1 / n] * n for _ in range(n)])
