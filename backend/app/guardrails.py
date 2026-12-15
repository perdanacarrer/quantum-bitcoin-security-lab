"""Security guardrails: reject real-world Bitcoin material.

This module is the single chokepoint for input validation. Every API route
that accepts user-supplied strings passes them through `assert_synthetic`.

Rules:
- Reject anything resembling a real Bitcoin address (base58check, bech32).
- Reject WIF private keys.
- Reject BIP39 seed phrases (12/15/18/21/24 common-word lists).
- Reject extended keys (xprv/xpub/tprv/tpub/zprv/zpub...).
- Reject RPC URLs.
- Reject raw hex private keys of the secp256k1 order or larger.
"""
from __future__ import annotations

import re
from typing import Iterable

from fastapi import HTTPException, status

# Base58 alphabet (Bitcoin)
_B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
_B58_RE = re.compile(rf"^[{re.escape(_B58)}]{{26,35}}$")
# Bech32 / Bech32m (bc1..., tb1...)
_BECH32_RE = re.compile(r"^(bc|tb|bcrt)1[02-9ac-hj-np-z]{6,87}$", re.IGNORECASE)
# Extended keys
_XKEY_RE = re.compile(r"^(xprv|xpub|tprv|tpub|yprv|ypub|zprv|zpub|Yprv|Ypub|Zprv|Zpub)[1-9A-HJ-NP-Za-km-z]{50,120}$")
# WIF: 5/K/L prefix, base58, 51 or 52 chars
_WIF_RE = re.compile(r"^[5KL9c][1-9A-HJ-NP-Za-km-z]{50,51}$")
# RPC URL
_RPC_RE = re.compile(r"^(https?|wss?)://", re.IGNORECASE)
# 64-char hex (raw 32-byte key) — we reject as "possibly real"
_RAW_HEX32_RE = re.compile(r"^[0-9a-fA-F]{64}$")
# Generic "long hex" that could be a txid
_TXID_RE = re.compile(r"^[0-9a-fA-F]{64}$")

# A small subset of the BIP39 English wordlist to detect seed phrases.
# We don't ship the full 2048-word list; instead we detect *any* 12/15/18/21/24
# space-separated lowercase alphabetic tokens as suspicious.
_BIP39_SHAPE_RE = re.compile(r"^([a-z]{3,8}\s+){11,23}[a-z]{3,8}$")


def _looks_like_bip39(text: str) -> bool:
    return bool(_BIP39_SHAPE_RE.match(text.strip().lower()))


def assert_synthetic(value: str, *, field: str = "input") -> str:
    """Raise HTTP 400 if `value` resembles real Bitcoin material."""
    if value is None:
        return value
    s = value.strip()

    if _BECH32_RE.match(s):
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            f"{field}: bech32 Bitcoin address rejected (educational mode).",
        )
    if _XKEY_RE.match(s):
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            f"{field}: extended key (xprv/xpub) rejected.",
        )
    if _WIF_RE.match(s) and len(s) in (51, 52):
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            f"{field}: WIF private key rejected.",
        )
    if _RAW_HEX32_RE.match(s):
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            f"{field}: 32-byte hex key rejected — use toy integers only.",
        )
    if _TXID_RE.match(s):
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            f"{field}: transaction id rejected.",
        )
    if _looks_like_bip39(s):
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            f"{field}: BIP39-style seed phrase rejected.",
        )
    if _RPC_RE.match(s):
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            f"{field}: RPC URL rejected — no network access in educational mode.",
        )
    # Base58 addresses (P2PKH / P2SH) — 26..35 chars, base58 charset,
    # starting with 1 or 3 (mainnet) or m/n/2 (testnet).
    if _B58_RE.match(s) and (s[0] in "13mn2"):
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            f"{field}: base58 Bitcoin address rejected.",
        )
    return s


def assert_synthetic_many(values: Iterable[str], *, field: str = "input") -> list[str]:
    return [assert_synthetic(v, field=field) for v in values]