def deep_total(items):
    result = 0
    for x in items:
        if isinstance(x, list):                 # 리스트면 그 안을 다시 더해요
            result = result + deep_total(x)
        else:
            result = result + x
    return result


if __name__ == "__main__":
    print(deep_total([1, 2, 3]))
    print(deep_total([1, [2, 3], [4, [5, 6]]]))
