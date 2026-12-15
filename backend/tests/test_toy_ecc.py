from app.crypto.toy_ecc import ToyCurve, find_generator, point_add, scalar_mult


def test_generator_on_curve():
    c = ToyCurve(17, 2, 2)
    G, order = find_generator(c)
    assert c.is_on_curve(G)
    assert order >= 3


def test_doubling_and_inverse():
    c = ToyCurve(17, 2, 2)
    G, _ = find_generator(c)
    # G + (-G) == infinity
    neg = (G[0], (-G[1]) % c.p)
    assert point_add(c, G, neg) is None


def test_scalar_mult_consistency():
    c = ToyCurve(17, 2, 2)
    G, order = find_generator(c)
    assert scalar_mult(c, order, G) is None
    assert scalar_mult(c, 1, G) == G
    assert scalar_mult(c, 2, G) == point_add(c, G, G)
    assert scalar_mult(c, 0, G) is None


def test_singular_curve_rejected():
    import pytest

    with pytest.raises(ValueError):
        ToyCurve(17, 0, 0)