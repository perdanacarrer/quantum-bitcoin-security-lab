from app.crypto.grover_demo import analyze


def test_quadratic_speedup_shape():
    a = analyze(16)
    assert a.space_size == 65536
    assert a.classical_expected == 32768
    assert a.grover_expected < a.classical_expected
    assert a.speedup > 10


def test_small_space():
    a = analyze(2)
    assert a.space_size == 4
    assert a.grover_expected <= a.classical_expected