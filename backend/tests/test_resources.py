from app.crypto.resource_estimator import estimate


def test_estimator_monotonic():
    a = estimate(100, 100, 1e-3, 10**6, 1e6, 1.0)
    b = estimate(1000, 100, 1e-3, 10**6, 1e6, 1.0)
    assert b.physical_qubits > a.physical_qubits


def test_estimator_positive_runtime():
    e = estimate(2330, 1000, 1e-3, 10**9, 1e6, 1.0)
    assert e.estimated_runtime_seconds > 0
    assert "NOT an operational" in e.disclaimer