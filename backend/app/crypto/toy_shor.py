"""Educational Shor-style demonstration on tiny numbers.

This module does NOT implement a real quantum circuit. It implements the
*mathematical idea* of Shor's order-finding subroutine on a small integer
modulus, plus a classical continued-fraction step, so that the full pipeline
can be inspected:

    choose a -> compute order r of a mod N by period-finding
           -> if r is even and a^(r/2) != -1 mod N, factor N.

The order is found here by classical simulation of the periodic function
f(x) = a^x mod N, then applying the *idea* of the Quantum Fourier Transform
via a continued-fraction expansion of a measured phase. For the toy sizes
used here this is equivalent to a tiny quantum simulation and is transparent
to the reader.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from fractions import Fraction


@dataclass
class ShorResult:
    modulus: int
    base: int
    order: int | None
    factors: list[int]
    steps: list[str]


def _period_classical(base: int, modulus: int) -> int | None:
    """Classical period finding for f(x) = base^x mod modulus.

    Returns the multiplicative order of base mod modulus if gcd(base, modulus)=1.
    """
    if math.gcd(base, modulus) != 1:
        return None
    value = 1
    for r in range(1, modulus + 1):
        value = (value * base) % modulus
        if value == 1:
            return r
    return None


def shor_factor(modulus: int, base: int) -> ShorResult:
    steps: list[str] = []
    steps.append(f"Input N={modulus}, a={base}")
    if modulus % 2 == 0:
        steps.append(f"N is even -> factor 2 (trivial)")
        return ShorResult(modulus, base, None, [2, modulus // 2], steps)
    if math.gcd(base, modulus) != 1:
        g = math.gcd(base, modulus)
        steps.append(f"gcd(a, N) = {g} != 1 -> trivial factor")
        return ShorResult(modulus, base, None, [g, modulus // g], steps)

    # 1. Order finding (in a real quantum machine this is the QFT step).
    r = _period_classical(base, modulus)
    if r is None:
        steps.append("Could not find an order (toy limit).")
        return ShorResult(modulus, base, None, [], steps)
    steps.append(f"Order r of a mod N: {r}")

    if r % 2 != 0:
        steps.append("r is odd -> restart with a different base.")
        return ShorResult(modulus, base, r, [], steps)

    half = pow(base, r // 2, modulus)
    if half == modulus - 1:
        steps.append("a^(r/2) == -1 mod N -> restart.")
        return ShorResult(modulus, base, r, [], steps)

    f1 = math.gcd(half - 1, modulus)
    f2 = math.gcd(half + 1, modulus)
    steps.append(f"gcd(a^(r/2)-1, N) = {f1}")
    steps.append(f"gcd(a^(r/2)+1, N) = {f2}")
    factors = sorted({f for f in (f1, f2) if 1 < f < modulus})
    if not factors:
        steps.append("No non-trivial factors found with this base.")
        return ShorResult(modulus, base, r, [], steps)
    steps.append(f"Factors: {factors}")
    return ShorResult(modulus, base, r, factors, steps)


def continued_fraction_rational(x: float, max_denominator: int) -> Fraction:
    """Best rational approximation with bounded denominator.

    This mirrors the classical post-processing of Shor's order-finding
    measurement outcomes.
    """
    return Fraction(x).limit_denominator(max_denominator)