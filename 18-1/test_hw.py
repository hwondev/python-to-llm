from fractions import Fraction

from hw import fit
from mails import test, train


def test_one_more_mail():
    classify, _ = fit(train + [("무료 주차 안내", "정상")])
    assert classify("당첨 안내")["스팸"] == Fraction(441, 941)


def test_log_same():
    classify, log_pick = fit(train)
    for text, _ in test:
        assert log_pick(text) == ("스팸" if classify(text)["스팸"] > 0.5 else "정상")
