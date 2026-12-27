# Architecture

This document describes the public product surface only. Proprietary operating details are intentionally excluded.

## Implementation status

- **Implemented in the reference package:** structured requests, deterministic policy evaluation, safety floors, verdicts, reasons, and request fingerprints.
- **Not in Mini:** advanced production capabilities are in the separate Pro edition; Premium is in preparation and not yet available.

```mermaid
flowchart LR
    A[Agent or automation] --> B[Action request]
    B --> C[Policy review]
    C --> D{Evidence sufficient?}
    D -- No --> E[FIX]
    D -- Yes --> F{Risk requires human approval?}
    F -- Yes, not approved --> G[ESCALATE]
    F -- Approved or not required --> H[PASS]
```

## Components

### Action request

A structured description of the intended action, its risk level, supporting evidence, and approval state.

### Policy review

Deterministic checks decide whether evidence is present and verified, whether approval is required, and whether the request must be fixed or escalated.

### Evidence

Evidence is a reference to a checkable source, such as a test run, document, transaction, or external data response. Unverified evidence cannot satisfy a high-risk request.

### Verdict

Each decision returns a verdict, reasons, and a request fingerprint. Persisting records and enforcing execution are the caller's responsibility in Mini.
