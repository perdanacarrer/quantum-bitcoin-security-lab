"""Bitcoin exposure scenario model (synthetic only)."""
from __future__ import annotations

from dataclasses import dataclass

from ..models.schemas import ExposureScenarioResponse

SCENARIO_EXPLANATIONS = {
    "hidden_pubkey": (
        "Public key has never been revealed on-chain (e.g. an unspent "
        "output with only a hash of the pubkey, as in a P2PKH output "
        "that has not been spent). A future quantum attacker cannot "
        "target a pubkey it cannot see."
    ),
    "revealed_after_spend": (
        "The public key was revealed when the output was spent. The "
        "output is now empty, but the same key may still control other "
        "unspent outputs, or be reused in a way that lets a future "
        "attacker with a quantum computer reconstruct the private key "
        "from the revealed pubkey."
    ),
    "reused": (
        "The same public key has been reused across many outputs. "
        "Each spend reveals the pubkey again, and a future attacker "
        "can aggregate information. Reuse also weakens privacy."
    ),
    "taproot_synthetic": (
        "Synthetic Taproot-style output. In real Bitcoin, Taproot key-path "
        "spends reveal the internal key (a Schnorr pubkey) directly, which "
        "is a larger exposed surface than a hashed P2PKH pubkey."
    ),
}

QUANTUM_RISK = {
    "hidden_pubkey": "low",
    "revealed_after_spend": "medium",
    "reused": "high",
    "taproot_synthetic": "high",
}


def evaluate(scenario: str, label: str) -> ExposureScenarioResponse:
    if scenario not in SCENARIO_EXPLANATIONS:
        raise ValueError(f"Unknown scenario: {scenario}")
    return ExposureScenarioResponse(
        scenario=scenario,
        label=label,
        pubkey_exposed=(scenario != "hidden_pubkey"),
        explanation=SCENARIO_EXPLANATIONS[scenario],
        theoretical_quantum_risk=QUANTUM_RISK[scenario],
    )