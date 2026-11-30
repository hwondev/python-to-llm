from reverse import reverse

def test_reverse():
    assert reverse("고양이") == "이양고"

def test_empty():
    assert reverse("") == ""
