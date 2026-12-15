from __future__ import annotations

from fastapi import APIRouter, HTTPException

from ..crypto.toy_shor import shor_factor
from ..models.schemas import ShorRequest, ShorResponse

router = APIRouter(prefix="/shor", tags=["shor"])


@router.post("/toy-factor", response_model=ShorResponse)
def toy_factor(req: ShorRequest) -> ShorResponse:
    if req.modulus % 2 == 0:
        # allowed; shor_factor handles it
        pass
    try:
        r = shor_factor(req.modulus, req.base)
    except Exception as e:  # noqa: BLE001
        raise HTTPException(400, f"Toy Shor failed: {e}") from e
    return ShorResponse(
        modulus=r.modulus,
        base=r.base,
        order=r.order,
        factors=r.factors,
        steps=r.steps,
    )