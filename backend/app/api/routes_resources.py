from __future__ import annotations

from fastapi import APIRouter

from ..crypto.resource_estimator import estimate
from ..models.schemas import ResourceEstimatorRequest, ResourceEstimatorResponse

router = APIRouter(prefix="/resource-estimator", tags=["resource-estimator"])


@router.post("/estimate", response_model=ResourceEstimatorResponse)
def estimate_route(req: ResourceEstimatorRequest) -> ResourceEstimatorResponse:
    e = estimate(
        logical_qubits=req.logical_qubits,
        physical_per_logical=req.physical_per_logical,
        gate_error_rate=req.gate_error_rate,
        logical_gate_count=req.logical_gate_count,
        clock_hz=req.clock_hz,
        surface_code_cycle_us=req.surface_code_cycle_us,
    )
    return ResourceEstimatorResponse(
        physical_qubits=e.physical_qubits,
        logical_gate_count=e.logical_gate_count,
        estimated_runtime_seconds=e.estimated_runtime_seconds,
        estimated_runtime_hours=e.estimated_runtime_hours,
        estimated_runtime_days=e.estimated_runtime_days,
        assumptions=e.assumptions,
        disclaimer=e.disclaimer,
    )