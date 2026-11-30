# 02-1 · 놀이기구 — if 안의 if
age = int(input("나이: "))
height = int(input("키(cm): "))

if age >= 8:
    if height >= 120:
        print("탈 수 있어요!")
    else:
        print("키가 120cm 이상이어야 해요.")
else:
    print("8살부터 탈 수 있어요.")
