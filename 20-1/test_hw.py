from bigram import model
from hw import pp
from names import names


def test_less_add_fits_front_better():           # 덜 더하면 배운 이름에는 더 잘 맞아요
    front = names[:30]
    assert pp(model(front, add=0.1), front) < pp(model(front, add=1), front)


def test_more_names_help_same_test():            # 같은 시험이면 많이 배운 쪽이 덜 헷갈려요
    test = names[45:]
    assert pp(model(names[:45], add=1), test) < pp(model(names[:30], add=1), test)
