# Theoretical Quantum Attack on Bitcoin ECDSA

Bitcoin's signature schemes (ECDSA on secp256k1 and, for Taproot, Schnorr on
secp256k1) are vulnerable in theory to Shor's algorithm. Shor's algorithm
solves the Elliptic Curve Discrete Logarithm Problem (ECDLP) in polynomial
time on a fault-tolerant quantum computer.

**This is not a practical attack today.** It requires:

- A large fault-tolerant quantum computer.
- Roughly 2,330 logical qubits and O(10^9–10^11) logical gates for a
  256-bit ECDLP (Gidney & Ekerå 2021), with substantial physical-qubit
  overhead for error correction.
- The target public key to be known (i.e. revealed on-chain).

The resource estimator in this repository is a transparent analytical model.
It is not an attack and makes no predictions about future hardware.