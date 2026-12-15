from app.crypto.classical_dlog import bsgs_dlog, brute_force_dlog
from app.crypto.toy_ecc import ToyCurve, find_generator, scalar_mult


def test_brute_force_recovers_secret():
    c = ToyCurve(17, 2, 2)
    G, order = find_generator(c)
    for k in (1, 3, 5, 7):
        Q = scalar_mult(c, k, G)
        if Q is None:
            continue
        r = brute_force_dlog(c, G, Q, order)
        assert r.recovered_secret == k


def test_bsgs_recovers_secret():
    c = ToyCurve(17, 2, 2)
    G, order = find_generator(c)
    for k in (1, 2, 4, 9):
        Q = scalar_mult(c, k, G)
        if Q is None:
            continue
        r = bsgs_dlog(c, G, Q, order)
        assert r.recovered_secret == k