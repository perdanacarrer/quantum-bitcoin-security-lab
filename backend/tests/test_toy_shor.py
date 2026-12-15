from app.crypto.toy_shor import shor_factor


def test_factor_15():
    r = shor_factor(15, 7)
    assert 3 in r.factors and 5 in r.factors


def test_factor_21():
    r = shor_factor(21, 2)
    assert 3 in r.factors and 7 in r.factors


def test_even_number_trivial():
    r = shor_factor(10, 3)
    assert 2 in r.factors