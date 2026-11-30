# 05-3 · 05-2 과제 답 — 0으로 채운 표 만들기
def make_table(rows, cols):
    """rows줄 cols칸짜리, 0으로 채운 표를 돌려줘요."""
    table = []
    for _ in range(rows):
        table.append([0] * cols)  # 줄마다 새 리스트
    return table

t = make_table(3, 4)
t[0][0] = 1
print(t)
print(t[0] is t[1])
