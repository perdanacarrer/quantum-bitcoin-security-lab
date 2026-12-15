import pytest
from fastapi import HTTPException

from app.guardrails import assert_synthetic


@pytest.mark.parametrize(
    "bad",
    [
        "bc1qw508d6qejxtdg4y5r3zarvary0c5xw7kygt080",
        "1BvBMSEYstWetqTFn5Au4m4GFg7xJaNVN2",
        "5HueCGU8rMjxEXxiPuD5BDku4MkFqeZyd4dZ1jvhTVqvbTLvyTJ",
        "xprv9s21ZrQH143K3QTDL4LXw2F7HEK3wJUD2nW2nRk4stbPy6cq3jPPqjiChkVvvNKmPGJxWUtg6LnF5kejMRNNU3TGtRBeJgk33yuGBxrMPHi",
        "abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon about",
        "http://127.0.0.1:8332",
        "a" * 64,
    ],
)
def test_rejects_real_material(bad):
    with pytest.raises(HTTPException) as ei:
        assert_synthetic(bad)
    assert ei.value.status_code == 400


def test_accepts_synthetic_label():
    assert assert_synthetic("synthetic-wallet-001") == "synthetic-wallet-001"