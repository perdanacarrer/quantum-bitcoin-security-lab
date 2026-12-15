from __future__ import annotations

from fastapi import APIRouter

from ..crypto.grover_demo import analyze
from ..models.schemas import GroverRequest, GroverResponse

router = APIRouter(prefix="/grover", tags=["grover"])


@router.post("/analyze", response_model=GroverResponse)
def analyze_route(req: GroverRequest) -> GroverResponse:
    a = analyze(req.n_bits)
    return GroverResponse(
        n_bits=a.n_bits,
        space_size=a.space_size,
        classical_expected=a.classical_expected,
        grover_expected=a.grover_expected,
        speedup=a.speedup,
        explanation=a.explanation,
    )