from __future__ import annotations

from fastapi import APIRouter

from ..models.schemas import TimelineYearRequest, TimelineYearResponse

router = APIRouter(prefix="/timeline", tags=["timeline"])


@router.post("/scenario", response_model=TimelineYearResponse)
def scenario(req: TimelineYearRequest) -> TimelineYearResponse:
    # Published estimates for a 256-bit ECDLP (Gidney & Ekerå 2021) are on the
    # order of ~2330 logical qubits. For 128-bit they are much smaller.
    required_logical = 2330 if req.target_bits == 256 else 1000
    provided_physical = req.logical_qubits * req.physical_per_logical
    feasible = req.logical_qubits >= required_logical
    explanation = (
        f"Scenario for year {req.year}: {req.logical_qubits} logical qubits "
        f"(~{provided_physical} physical). A 256-bit ECDLP estimate is ~{required_logical} "
        f"logical qubits. Feasibility under this scenario: {feasible}. "
        f"This is a hypothetical scenario, NOT a prediction."
    )
    return TimelineYearResponse(
        year=req.year,
        required_logical_qubits=required_logical,
        provided_physical_qubits=provided_physical,
        feasible=feasible,
        explanation=explanation,
    )