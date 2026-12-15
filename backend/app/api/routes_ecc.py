from __future__ import annotations

from fastapi import APIRouter, HTTPException

from ..crypto.toy_ecc import (
    ToyCurve,
    find_generator,
    scalar_mult,
)
from ..models.schemas import ToyKeyRequest, ToyKeyResponse

router = APIRouter(prefix="/toy-ecc", tags=["toy-ecc"])


@router.post("/keypair", response_model=ToyKeyResponse)
def keypair(req: ToyKeyRequest) -> ToyKeyResponse:
    curve = ToyCurve(req.curve.p, req.curve.a, req.curve.b)
    G, order = find_generator(curve)
    if req.private_key >= order:
        raise HTTPException(400, f"private_key must be < group order ({order})")
    pub = scalar_mult(curve, req.private_key, G)
    return ToyKeyResponse(
        curve=req.curve,
        generator=G,
        group_order=order,
        private_key=req.private_key,
        public_key=pub,
    )