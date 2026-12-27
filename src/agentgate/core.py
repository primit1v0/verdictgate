"""Deterministic, public-safe reference implementation for AgentGate.

This module demonstrates the product contract only. It contains no production
policy, prompts, credentials, or proprietary operating procedures.

The reference implementation checks that evidence is marked verified; it
does not verify the authenticity of that evidence. Authenticity checks are
the responsibility of the calling production system.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from datetime import UTC, datetime
from enum import StrEnum
from typing import Any


class Verdict(StrEnum):
    PASS = "PASS"
    FIX = "FIX"
    ESCALATE = "ESCALATE"


@dataclass(frozen=True)
class Evidence:
    source: str
    reference: str
    verified: bool = False


@dataclass(frozen=True)
class ActionRequest:
    action: str
    risk: str
    evidence: tuple[Evidence, ...] = ()
    human_approved: bool = False

    def fingerprint(self) -> str:
        payload = {
            "action": self.action,
            "risk": self.risk.lower(),
            "evidence": [
                {
                    "source": item.source,
                    "reference": item.reference,
                    "verified": item.verified,
                }
                for item in self.evidence
            ],
            "human_approved": self.human_approved,
        }
        encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
        return hashlib.sha256(encoded).hexdigest()


@dataclass(frozen=True)
class Policy:
    """Configurable policy with non-removable safety floors.

    Critical actions always require human approval. High and critical
    actions always require verified evidence. Configuration may add
    requirements, but it cannot remove these floors.
    """

    approval_required_for: frozenset[str] = field(
        default_factory=lambda: frozenset({"high", "critical"})
    )
    verified_evidence_required_for: frozenset[str] = field(
        default_factory=lambda: frozenset({"medium", "high", "critical"})
    )

    def __post_init__(self) -> None:
        known = {"low", "medium", "high", "critical"}
        approval = frozenset(
            value.strip().lower() for value in self.approval_required_for
        ) | {"critical"}
        evidence = frozenset(
            value.strip().lower()
            for value in self.verified_evidence_required_for
        ) | {"high", "critical"}
        unknown = (approval | evidence) - known
        if unknown:
            raise ValueError(f"Unknown risk level(s): {sorted(unknown)}")
        object.__setattr__(self, "approval_required_for", approval)
        object.__setattr__(self, "verified_evidence_required_for", evidence)


@dataclass(frozen=True)
class Decision:
    verdict: Verdict
    reasons: tuple[str, ...]
    request_fingerprint: str
    decided_at: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "verdict": self.verdict.value,
            "reasons": list(self.reasons),
            "request_fingerprint": self.request_fingerprint,
            "decided_at": self.decided_at,
        }


def evaluate(request: ActionRequest, policy: Policy | None = None) -> Decision:
    """Evaluate a request without executing it."""

    active_policy = policy or Policy()
    risk = request.risk.strip().lower()
    reasons: list[str] = []

    if not request.action.strip():
        reasons.append("Action is required.")
    if risk not in {"low", "medium", "high", "critical"}:
        reasons.append("Risk must be low, medium, high, or critical.")

    if reasons:
        verdict = Verdict.FIX
    elif risk in active_policy.verified_evidence_required_for and not any(
        item.verified and item.source.strip() and item.reference.strip()
        for item in request.evidence
    ):
        verdict = Verdict.FIX
        reasons.append("Verified evidence is required for this risk level.")
    elif risk in active_policy.approval_required_for and not request.human_approved:
        verdict = Verdict.ESCALATE
        reasons.append("Human approval is required for this risk level.")
    else:
        verdict = Verdict.PASS
        reasons.append("Request satisfies the reference policy.")

    return Decision(
        verdict=verdict,
        reasons=tuple(reasons),
        request_fingerprint=request.fingerprint(),
        decided_at=datetime.now(UTC).isoformat(),
    )
