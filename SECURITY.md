
### `SECURITY.md`

```markdown
# Security Policy

This project is strictly educational. It must not be extended into a tool that
targets real Bitcoin keys, addresses, or infrastructure.

## Guardrails

- `SECURITY_MODE` must equal `EDUCATIONAL_ONLY`. Any other value causes the
  backend to fail at startup.
- `BITCOIN_RPC_URL` must not be set. Setting it causes the backend to fail at
  startup.
- `backend/app/guardrails.py` rejects, at API boundaries:
  - Bech32 addresses (`bc1...`, `tb1...`, `bcrt1...`)
  - Base58 addresses (P2PKH, P2SH)
  - WIF private keys
  - Extended keys (`xprv`, `xpub`, `tprv`, ...)
  - BIP39-style seed phrases
  - RPC URLs
  - 32-byte hex keys and transaction IDs

## Reporting

This repository is a research/education artifact. Security issues in the lab
itself can be reported via the usual channel for the repository.