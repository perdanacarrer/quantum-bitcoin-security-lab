"""Analytical resource estimator for a hypothetical Shor attack on secp256k1.

This is a *model*, not an attack. It takes assumptions (logical qubits,
physical qubits per logical qubit, gate count, clock speed) and returns
estimated physical qubits and runtime. Published literature (e.g. Roetteler
et al. 2017, Gidney & Ekerå 2021) suggests on the order of ~2330 logical
qubits and ~1e9-1e11 logical gates for a 256-bit ECDLP, with runtime
depending heavily on the surface-code cycle and clock rate.

The UI must always show the disclaimer.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ResourceEstimate:
    physical_qubits: int
    logical_gate_count: int
    estimated_runtime_seconds: float
    estimated_runtime_hours: float
    estimated_runtime_days: float
    assumptions: list[str]
    disclaimer: str


DISCLAIMER = (
    "Theoretical resource model only. This is NOT an operational Bitcoin "
    "attack and makes no prediction about future hardware availability."
)


def estimate(
    logical_qubits: int,
    physical_per_logical: int,
    gate_error_rate: float,
    logical_gate_count: int,
    clock_hz: float,
    surface_code_cycle_us: float,
) -> ResourceEstimate:
    physical = logical_qubits * physical_per_logical

    # Each logical gate requires a number of surface-code cycles that grows
    # with 1/error_rate. This is a deliberately simple, transparent model:
    # cycles_per_gate ~ log(1/p) * d where d ~ 2*log10(1/p) (very rough).
    # We use a single "cycles per logical gate" multiplier for clarity.
    if gate_error_rate <= 0:
        raise ValueError("gate_error_rate must be > 0")
    cycles_per_gate = max(1.0, 2.0 * (1.0 / gate_error_rate) ** 0.5)

    cycle_seconds = surface_code_cycle_us * 1e-6
    # Total time = (logical gates * cycles/gate) * cycle_seconds / clock_parallelism
    # We assume a modest parallelism factor of logical_qubits.
    parallelism = max(1, logical_qubits)
    total_cycles = (logical_gate_count * cycles_per_gate) / parallelism
    runtime_seconds = total_cycles * cycle_seconds

    assumptions = [
        f"logical_qubits = {logical_qubits}",
        f"physical_per_logical = {physical_per_logical}",
        f"gate_error_rate = {gate_error_rate}",
        f"logical_gate_count = {logical_gate_count}",
        f"clock_hz = {clock_hz}",
        f"surface_code_cycle_us = {surface_code_cycle_us}",
        f"derived cycles_per_gate ~ {cycles_per_gate:.3f}",
        f"assumed logical parallelism = {parallelism}",
    ]

    return ResourceEstimate(
        physical_qubits=physical,
        logical_gate_count=logical_gate_count,
        estimated_runtime_seconds=runtime_seconds,
        estimated_runtime_hours=runtime_seconds / 3600.0,
        estimated_runtime_days=runtime_seconds / 86400.0,
        assumptions=assumptions,
        disclaimer=DISCLAIMER,
    )