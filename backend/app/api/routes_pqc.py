from __future__ import annotations

from fastapi import APIRouter

from ..models.schemas import PQCComparisonResponse, SignatureScheme

router = APIRouter(prefix="/pqc", tags=["pqc"])

_SCHEMES = [
    SignatureScheme(
        name="ECDSA (secp256k1)",
        family="Elliptic curve",
        classical_security_bits=128,
        quantum_security_bits=0,
        signature_bytes=71,
        public_key_bytes=33,
        verification_cost="low",
        notes="Broken by Shor's algorithm in theory. Current Bitcoin signature scheme.",
    ),
    SignatureScheme(
        name="Schnorr (BIP-340)",
        family="Elliptic curve",
        classical_security_bits=128,
        quantum_security_bits=0,
        signature_bytes=64,
        public_key_bytes=32,
        verification_cost="low",
        notes="Used by Taproot. Same Shor-vulnerability as ECDSA.",
    ),
    SignatureScheme(
        name="ML-DSA (Dilithium)",
        family="Lattice",
        classical_security_bits=128,
        quantum_security_bits=128,
        signature_bytes=2420,
        public_key_bytes=1312,
        verification_cost="medium",
        notes="NIST PQC standard. Much larger signatures; would require protocol changes.",
    ),
    SignatureScheme(
        name="SLH-DSA (SPHINCS+)",
        family="Hash-based",
        classical_security_bits=128,
        quantum_security_bits=128,
        signature_bytes=7856,
        public_key_bytes=32,
        verification_cost="high",
        notes="Stateless hash-based. Very large signatures. Relies only on hash security.",
    ),
    SignatureScheme(
        name="Falcon (FN-DSA)",
        family="Lattice",
        classical_security_bits=128,
        quantum_security_bits=128,
        signature_bytes=666,
        public_key_bytes=897,
        verification_cost="medium",
        notes="Compact lattice signature; verification is more complex than Dilithium.",
    ),
]


@router.get("/compare", response_model=PQCComparisonResponse)
def compare() -> PQCComparisonResponse:
    return PQCComparisonResponse(
        schemes=_SCHEMES,
        notes=(
            "Signature and public-key sizes are approximate and vary by "
            "parameter set. Bitcoin's on-chain footprint is a first-order "
            "constraint for any migration."
        ),
    )