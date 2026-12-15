"""Pydantic schemas for API requests and responses."""
from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field, conint


# ---- Toy ECC ---------------------------------------------------------------

class ToyCurveParams(BaseModel):
    p: conint(ge=5, le=10_000) = Field(default=17, description="Prime field modulus (toy).")
    a: int = Field(default=2)
    b: int = Field(default=2)


class ToyKeyRequest(BaseModel):
    private_key: conint(ge=1, le=10_000) = Field(default=7)
    curve: ToyCurveParams = Field(default_factory=ToyCurveParams)


class ToyKeyResponse(BaseModel):
    curve: ToyCurveParams
    generator: tuple[int, int]
    group_order: int
    private_key: int
    public_key: tuple[int, int] | None
    note: str = "TOY PARAMETER ONLY — NOT BITCOIN"


# ---- Classical DLOG --------------------------------------------------------

class ClassicalDLogRequest(BaseModel):
    curve: ToyCurveParams = Field(default_factory=ToyCurveParams)
    private_key: conint(ge=1, le=10_000) = Field(default=7)
    algorithm: Literal["brute_force", "bsgs"] = "bsgs"


class ClassicalDLogResponse(BaseModel):
    algorithm: str
    recovered_secret: int | None
    operations: int
    elapsed_ms: float
    group_size: int
    note: str = "TOY PARAMETER ONLY — NOT BITCOIN"


# ---- Shor toy --------------------------------------------------------------

class ShorRequest(BaseModel):
    modulus: conint(ge=3, le=200) = Field(default=15)
    base: conint(ge=2, le=200) = Field(default=7)


class ShorResponse(BaseModel):
    modulus: int
    base: int
    order: int | None
    factors: list[int]
    steps: list[str]
    note: str = "Toy parameters only — demonstrates the mathematical idea, not an attack."


# ---- Grover ----------------------------------------------------------------

class GroverRequest(BaseModel):
    n_bits: conint(ge=2, le=24) = Field(default=16, description="Toy search-space width.")
    target: str | None = Field(default=None, description="Hex digest to find (toy).")


class GroverResponse(BaseModel):
    n_bits: int
    space_size: int
    classical_expected: int
    grover_expected: int
    speedup: float
    explanation: str


# ---- Resource estimator ----------------------------------------------------

class ResourceEstimatorRequest(BaseModel):
    logical_qubits: conint(ge=1, le=100_000) = 2330
    physical_per_logical: conint(ge=1, le=10_000) = 1000
    gate_error_rate: float = Field(default=1e-3, gt=0, lt=1)
    logical_gate_count: conint(ge=1, le=10**15) = 10**10
    clock_hz: float = Field(default=1e6, gt=0)
    surface_code_cycle_us: float = Field(default=1.0, gt=0)


class ResourceEstimatorResponse(BaseModel):
    physical_qubits: int
    logical_gate_count: int
    estimated_runtime_seconds: float
    estimated_runtime_hours: float
    estimated_runtime_days: float
    assumptions: list[str]
    disclaimer: str


# ---- Bitcoin model ---------------------------------------------------------

class ExposureScenarioRequest(BaseModel):
    scenario: Literal["hidden_pubkey", "revealed_after_spend", "reused", "taproot_synthetic"]
    synthetic_label: str = Field(default="synthetic-wallet-001", max_length=64)


class ExposureScenarioResponse(BaseModel):
    scenario: str
    label: str
    pubkey_exposed: bool
    explanation: str
    theoretical_quantum_risk: Literal["low", "medium", "high"]


# ---- PQC comparison --------------------------------------------------------

class SignatureScheme(BaseModel):
    name: str
    family: str
    classical_security_bits: int
    quantum_security_bits: int
    signature_bytes: int
    public_key_bytes: int
    verification_cost: str
    notes: str


class PQCComparisonResponse(BaseModel):
    schemes: list[SignatureScheme]
    notes: str


# ---- Timeline --------------------------------------------------------------

class TimelineYearRequest(BaseModel):
    year: conint(ge=2025, le=2100) = 2035
    logical_qubits: conint(ge=1, le=10_000_000) = 2330
    physical_per_logical: conint(ge=1, le=100_000) = 1000
    gate_speed_hz: float = Field(default=1e6, gt=0)
    target_bits: Literal[128, 256] = 256


class TimelineYearResponse(BaseModel):
    year: int
    required_logical_qubits: int
    provided_physical_qubits: int
    feasible: bool
    explanation: str