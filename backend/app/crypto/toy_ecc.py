"""Toy elliptic curve over a prime field.

y^2 = x^3 + a*x + b  (mod p)

This module intentionally uses tiny parameters so that a reader can verify
every step by hand. It is NOT secp256k1 and cannot be used to derive real
Bitcoin keys.

The point of this module is to show the *shape* of the key relationship:

    private_key --(scalar mult)--> public_key

Reversing scalar multiplication is the Elliptic Curve Discrete Logarithm
Problem (ECDLP), which classically has no known polynomial-time algorithm.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

Point = tuple[int, int] | None  # None == point at infinity


@dataclass(frozen=True)
class ToyCurve:
    p: int
    a: int
    b: int

    def __post_init__(self) -> None:
        if self.p < 5:
            raise ValueError("p must be >= 5")
        # Non-singularity: 4a^3 + 27b^2 != 0 mod p
        disc = (4 * pow(self.a, 3, self.p) + 27 * pow(self.b, 2, self.p)) % self.p
        if disc == 0:
            raise ValueError("Singular curve: 4a^3 + 27b^2 == 0 mod p")

    def is_on_curve(self, P: Point) -> bool:
        if P is None:
            return True
        x, y = P
        lhs = (y * y) % self.p
        rhs = (x * x * x + self.a * x + self.b) % self.p
        return lhs == rhs


def _inv_mod(x: int, p: int) -> int:
    x %= p
    if x == 0:
        raise ZeroDivisionError("no inverse of 0 mod p")
    return pow(x, -1, p)


def point_add(curve: ToyCurve, P: Point, Q: Point) -> Point:
    """Add two points on `curve`. Handles infinity, doubling, and inverses."""
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q

    if x1 == x2 and (y1 + y2) % curve.p == 0:
        # P == -Q
        return None

    if P == Q:
        # Doubling: lambda = (3x^2 + a) / 2y
        num = (3 * x1 * x1 + curve.a) % curve.p
        den = (2 * y1) % curve.p
        lam = (num * _inv_mod(den, curve.p)) % curve.p
    else:
        num = (y2 - y1) % curve.p
        den = (x2 - x1) % curve.p
        lam = (num * _inv_mod(den, curve.p)) % curve.p

    x3 = (lam * lam - x1 - x2) % curve.p
    y3 = (lam * (x1 - x3) - y1) % curve.p
    return (x3, y3)


def scalar_mult(curve: ToyCurve, k: int, P: Point) -> Point:
    """Double-and-add scalar multiplication. O(log k) group operations."""
    if k < 0:
        raise ValueError("k must be non-negative")
    if k == 0 or P is None:
        return None
    result: Point = None
    addend: Point = P
    while k:
        if k & 1:
            result = point_add(curve, result, addend)
        addend = point_add(curve, addend, addend)
        k >>= 1
    return result


def find_generator(curve: ToyCurve) -> tuple[tuple[int, int], int]:
    """Find a generator point and the group order. Small p only."""
    points: list[tuple[int, int]] = []
    for x in range(curve.p):
        rhs = (x * x * x + curve.a * x + curve.b) % curve.p
        for y in range(curve.p):
            if (y * y) % curve.p == rhs:
                points.append((x, y))
    if not points:
        raise ValueError("No points on curve")

    # The group order (including infinity) is len(points)+1 by Hasse for tiny p,
    # but we compute the actual order of the group by checking scalar multiples
    # of an arbitrary point. For robustness we try points until we find a
    # generator (order == group size).
    group_order = len(points) + 1  # includes point at infinity
    for P in points:
        # Order of P: smallest k>0 with k*P == infinity
        Q: Point = P
        for k in range(1, group_order + 2):
            if Q is None:
                break
            Q = point_add(curve, Q, P)
        else:
            continue
        if k == group_order:
            return P, group_order
    # Fallback: return the first point and its order
    P = points[0]
    Q = P
    for k in range(1, group_order + 2):
        if Q is None:
            return P, k
        Q = point_add(curve, Q, P)
    raise RuntimeError("Could not find a generator")