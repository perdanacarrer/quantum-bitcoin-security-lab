from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    r = client.get("/api/health")
    assert r.status_code == 200
    assert r.json()["security_mode"] == "EDUCATIONAL_ONLY"


def test_toy_ecc_keypair():
    r = client.post("/api/toy-ecc/keypair", json={"private_key": 7})
    assert r.status_code == 200
    body = r.json()
    assert body["public_key"] is not None
    assert body["note"] == "TOY PARAMETER ONLY — NOT BITCOIN"


def test_classical_dlog():
    r = client.post(
        "/api/classical-dlog/solve",
        json={"private_key": 7, "algorithm": "bsgs"},
    )
    assert r.status_code == 200
    assert r.json()["recovered_secret"] == 7


def test_shor_toy():
    r = client.post("/api/shor/toy-factor", json={"modulus": 15, "base": 7})
    assert r.status_code == 200
    assert "3" in [str(f) for f in r.json()["factors"]]


def test_grover_analyze():
    r = client.post("/api/grover/analyze", json={"n_bits": 16})
    assert r.status_code == 200
    assert r.json()["speedup"] > 1


def test_resource_estimator():
    r = client.post("/api/resource-estimator/estimate", json={})
    assert r.status_code == 200
    body = r.json()
    assert body["physical_qubits"] > 0
    assert "NOT an operational" in body["disclaimer"]


def test_exposure_rejects_real_label():
    r = client.post(
        "/api/bitcoin-model/exposure",
        json={
            "scenario": "reused",
            "synthetic_label": "1BvBMSEYstWetqTFn5Au4m4GFg7xJaNVN2",
        },
    )
    assert r.status_code == 400


def test_pqc_compare():
    r = client.get("/api/pqc/compare")
    assert r.status_code == 200
    names = [s["name"] for s in r.json()["schemes"]]
    assert "ECDSA (secp256k1)" in names
    assert "ML-DSA (Dilithium)" in names


def test_timeline():
    r = client.post("/api/timeline/scenario", json={"year": 2035})
    assert r.status_code == 200
    assert "NOT a prediction" in r.json()["explanation"]