def count_moves(n):
    if n == 0:
        return 0
    return count_moves(n - 1) + 1 + count_moves(n - 1)


if __name__ == "__main__":
    for n in range(1, 11):
        print(n, count_moves(n))
    print(64, 2 ** 64 - 1)
