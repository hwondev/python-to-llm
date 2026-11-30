# 05-2 · 표(리스트 안의 리스트)를 만드는 두 방법
wrong = [[0] * 3] * 3      # 같은 줄 하나를 세 번 가리켜요
wrong[0][0] = 1
print("곱하기로", wrong)

right = []
for _ in range(3):
    right.append([0] * 3)  # 줄마다 새 리스트
right[0][0] = 1
print("반복으로", right)

print(wrong[0] is wrong[1], right[0] is right[1])
