# Bitcoin Cryptography Notes

- **Private key → public key**: scalar multiplication on secp256k1.
- **Public key → address**: hashing (RIPEMD-160 of SHA-256 for P2PKH; Bech32
  for SegWit; Taproot uses a tweaked x-only pubkey).
- **Signatures**: ECDSA (legacy) and Schnorr (Taproot).
- **Hashing**: SHA-256 for PoW and key derivations; SHA-256 + RIPEMD-160 for
  addresses.

Public key exposure matters:
- P2PKH outputs reveal only a hash of the pubkey until they are spent.
- When a P2PKH output is spent, the pubkey is revealed.
- Reused pubkeys are re-revealed on every spend.
- Taproot key-path spends reveal the internal key directly.

Grover's algorithm affects preimage search (roughly 2^128 for SHA-256), not
signature security. It does not break SHA-256.