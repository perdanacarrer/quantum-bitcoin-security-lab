from __future__ import annotations

from fastapi import APIRouter, HTTPException

from ..guardrails import assert_synthetic
from ..models.schemas import ExposureScenarioRequest, ExposureScenarioResponse
from ..services.bitcoin_model import evaluate

router = APIRouter(prefix="/bitcoin-model", tags=["bitcoin-model"])


@router.post("/exposure", response_model=ExposureScenarioResponse)
def exposure(req: ExposureScenarioRequest) -> ExposureScenarioResponse:
    # The label must not look like a real address / key.
    label = assert_synthetic(req.synthetic_label, field="synthetic_label")
    try:
        return evaluate(req.scenario, label)
    except ValueError as e:
        raise HTTPException(400, str(e)) from e