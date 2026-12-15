# Post-Quantum Migration

Candidate signature schemes:

- **ML-DSA (Dilithium)** — lattice-based, NIST standard, ~2.4 KB signatures.
- **SLH-DSA (SPHINCS+)** — hash-based, ~7.9 KB signatures, relies only on
  hash security.
- **Falcon (FN-DSA)** — lattice-based, ~666 B signatures, more complex
  verification.

Trade-offs for Bitcoin:

- Larger signatures and public keys increase on-chain footprint.
- New script/sigops rules would be needed.
- Hybrid schemes (ECDSA + PQ) are attractive for transition periods.
- Address reuse and pubkey exposure remain relevant during migration.