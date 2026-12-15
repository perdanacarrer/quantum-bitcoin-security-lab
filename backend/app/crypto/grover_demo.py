"""Toy Grover demonstration.

We do NOT run Grover on a real quantum simulator here. Instead we compute
the *quadratic speedup* in expectation:

    classical expected iterations over an unstructured space of size N: N/2
    Grover  expected iterations: (pi/4) * sqrt(N)

This is a mathematical fact about Grover's algorithm and the module
returns those numbers so the UI can visualise the gap. It is honest: we
do not pretend to run a quantum circuit.
"""
from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass
class GroverAnalysis:
    n_bits: int
    space_size: int
    classical_expected: int
    grover_expected: int
    speedup: float
    explanation: str


def analyze(n_bits: int) -> GroverAnalysis:
    if n_bits < 2 or n_bits > 32:
        raise ValueError("n_bits must be in [2, 32] for the toy demo")
    N = 1 << n_bits
    classical = max(1, N // 2)
    grover = max(1, math.ceil((math.pi / 4.0) * math.sqrt(N)))
    speedup = classical / grover
    return GroverAnalysis(
        n_bits=n_bits,
        space_size=N,
        classical_expected=classical,
        grover_expected=grover,
        speedup=speedup,
        explanation=(
            "Grover gives a quadratic speedup: O(sqrt(N)) vs O(N). "
            "For SHA-256 preimage search this would reduce a 256-bit "
            "search from 2^256 to about 2^128, which is still impractical "
            "and is a *preimage* attack, not a break of SHA-256's "
            "collision resistance or of the Bitcoin protocol."
        ),
    )