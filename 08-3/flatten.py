def flatten(items):
    result = []
    for x in items:
        if isinstance(x, list):                 # 리스트면 그 안을 다시 펴요
            result = result + flatten(x)
        else:
            result = result + [x]
    return result


if __name__ == "__main__":
    print(flatten([1, [2, 3], [4, [5, 6]]]))
    print(flatten([]))
