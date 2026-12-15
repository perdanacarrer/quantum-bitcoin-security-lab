"""Classical discrete-log solvers on toy groups.

Two algorithms:
- brute_force: O(n) — iterate k = 1..n-1, return first k with k*G == Q.
- bsgs: O(sqrt(n)) — Baby-Step Giant-Step.

These are *educational* implementations on tiny groups. They are not
competitive with any real-world algorithm and are not applied to secp256k1.
"""
from __future__ import annotations

import math
import time
from dataclasses import dataclass

from .toy_ecc import Point, ToyCurve, point_add, scalar_mult


@dataclass
class DLogResult:
    algorithm: str
    recovered_secret: int | None
    operations: int
    elapsed_ms: float
    group_size: int


def brute_force_dlog(
    curve: ToyCurve,
    G: tuple[int, int],
    Q: tuple[int, int],
    group_order: int,
) -> DLogResult:
    t0 = time.perf_counter()
    ops = 0
    cur: Point = None
    for k in range(1, group_order):
        cur = point_add(curve, cur, G)
        ops += 1
        if cur == Q:
            return DLogResult(
                "brute_force",
                k,
                ops,
                (time.perf_counter() - t0) * 1000.0,
                group_order,
            )
    return DLogResult(
        "brute_force",
        None,
        ops,
        (time.perf_counter() - t0) * 1000.0,
        group_order,
    )


def bsgs_dlog(
    curve: ToyCurve,
    G: tuple[int, int],
    Q: tuple[int, int],
    group_order: int,
) -> DLogResult:
    """Baby-Step Giant-Step: O(sqrt(n)) time and space."""
    t0 = time.perf_counter()
    m = math.isqrt(group_order) + 1
    ops = 0

    # Baby steps: G^j for j in [0, m)
    table: dict[Point, int] = {}
    cur: Point = None
    for j in range(m):
        if cur not in table:
            table[cur] = j
        cur = point_add(curve, cur, G)
        ops += 1

    # Giant step: -(m*G)
    mG = scalar_mult(curve, m, G)
    # Compute -G from G: for curve y^2 = x^3 + ax + b, -(x,y) = (x, -y)
    neg_G = (G[0], (-G[1]) % curve.p)
    giant_factor = scalar_mult(curve, m, neg_G)

    gamma: Point = Q
    for i in range(m + 1):
        if gamma in table:
            j = table[gamma]
            candidate = i * m + j
            if candidate < group_order and scalar_mult(curve, candidate, G) == Q:
                return DLogResult(
                    "bsgs",
                    candidate,
                    ops,
                    (time.perf_counter() - t0) * 1000.0,
                    group_order,
                )
        gamma = point_add(curve, gamma, giant_factor)
        ops += 1

    return DLogResult(
        "bsgs", None, ops, (time.perf_counter() - t0) * 1000.0, group_order
    )