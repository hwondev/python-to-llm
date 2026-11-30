# 02-1 · 놀이기구를 and 하나로
age = int(input("나이: "))
height = int(input("키(cm): "))

if age >= 8 and height >= 120:
    print("탈 수 있어요!")
else:
    print("못 타요. 8살 이상 · 키 120cm 이상")
