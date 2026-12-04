from names import names

chars = ["."] + sorted({ch for name in names for ch in name})   # "." = 이름의 시작과 끝 (05-3)
at = {ch: i for i, ch in enumerate(chars)}


def pairs(name):                                 # "서준" → (., 서) (서, 준) (준, .)
    word = "." + name + "."
    return zip(word, word[1:])


def model(data, add=0):                          # 바이그램 확률표: 앞 글자 줄마다 다음 글자 확률
    n = len(chars)
    counts = [[0] * n for _ in range(n)]
    for name in data:
        for a, b in pairs(name):
            counts[at[a]][at[b]] += 1
    table = []
    for row in counts:
        total = sum(row) + add * n
        table.append([(k + add) / total if total else 0.0 for k in row])
    return table
