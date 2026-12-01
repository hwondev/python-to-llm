from grad import bowl

marks = " .:-=+*#"                                   # 높이가 1 오를 때마다 다음 글자
for y in [1.5 - 0.25 * j for j in range(13)]:
    row = ""
    for x in [-3.0 + 0.25 * i for i in range(25)]:
        level = int(bowl([x, y]))
        row += marks[level] if level < len(marks) else " "
    print(row)
