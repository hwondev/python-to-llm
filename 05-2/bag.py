# 05-2 · 기본값으로 리스트를 쓰면 생기는 일
def add_bad(item, bag=[]):
    bag.append(item)
    return bag


def add_good(item, bag=None):
    if bag is None:
        bag = []
    bag.append(item)
    return bag


print(add_bad("사과"))
print(add_bad("배"))
print(add_good("사과"))
print(add_good("배"))
