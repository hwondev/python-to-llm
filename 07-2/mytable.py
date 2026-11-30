# 07-2 · 딕셔너리 속을 흉내 낸 작은 해시 표
SIZE = 8

def my_hash(key):
    """글자 번호를 모두 더한 값 — 진짜 hash()보다 단순한 연습용"""
    total = 0
    for ch in key:
        total += ord(ch)
    return total

table = [[] for i in range(SIZE)]    # 칸 8개, 칸마다 빈 리스트

def put(key, value):
    slot = table[my_hash(key) % SIZE]
    for pair in slot:
        if pair[0] == key:           # 이미 있는 키면 값만 바꾸기
            pair[1] = value
            return
    slot.append([key, value])        # 없으면 칸 끝에 새 짝

def get(key):
    slot = table[my_hash(key) % SIZE]
    for pair in slot:
        if pair[0] == key:
            return pair[1]
    raise KeyError(key)

if __name__ == "__main__":
    put("서준", 7)
    put("하은", 7)
    put("도윤", 8)
    put("준서", 9)
    for i in range(SIZE):
        print(i, table[i])
    print(get("하은"), get("준서"))
