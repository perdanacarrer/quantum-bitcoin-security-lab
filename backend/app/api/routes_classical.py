from __future__ import annotations

from fastapi import APIRouter, HTTPException

from ..crypto.classical_dlog import bsgs_dlog, brute_force_dlog
from ..crypto.toy_ecc import ToyCurve, find_generator, scalar_mult
from ..models.schemas import ClassicalDLogRequest, ClassicalDLogResponse

router = APIRouter(prefix="/classical-dlog", tags=["classical-dlog"])


@router.post("/solve", response_model=ClassicalDLogResponse)
def solve(req: ClassicalDLogRequest) -> ClassicalDLogResponse:
    curve = ToyCurve(req.curve.p, req.curve.a, req.curve.b)
    G, order = find_generator(curve)
    if req.private_key >= order:
        raise HTTPException(400, f"private_key must be < group order ({order})")
    Q = scalar_mult(curve, req.private_key, G)
    if Q is None:
        raise HTTPException(400, "public key is the point at infinity")
    if req.algorithm == "brute_force":
        if order > 5000:
            raise HTTPException(400, "brute force is restricted to tiny groups (<5000)")
        r = brute_force_dlog(curve, G, Q, order)
    else:
        if order > 100_000_000:
            raise HTTPException(400, "BSGS is restricted to toy groups (<1e8)")
        r = bsgs_dlog(curve, G, Q, order)
    return ClassicalDLogResponse(
        algorithm=r.algorithm,
        recovered_secret=r.recovered_secret,
        operations=r.operations,
        elapsed_ms=r.elapsed_ms,
        group_size=r.group_size,
    )