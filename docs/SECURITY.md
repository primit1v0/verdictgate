# Security model

## Principles

1. **Fail closed.** Missing evidence or approval blocks consequential action.
2. **Least privilege.** Approval is scoped to one reviewed action.
3. **Human stop.** A human can pause, reject, or escalate at any point.
4. **No secret sprawl.** Credentials and private data do not belong in requests, logs, examples, or source control.
5. **Evidence over assertion.** Claims that affect a decision must be checkable.
6. **Independent audit.** Production and on-chain expansion require external review.

## Threats considered

- Prompt injection and persuasive external content.
- Unverified skills, plugins, and dependencies.
- Missing or stale evidence.
- Unauthorized scheduled or on-chain action.
- Lost decision history.
- Accidental disclosure through public material.

## Honest limits

No policy engine can prove that every semantic deception will be caught. AgentGate therefore combines deterministic checks, evidence requirements, human escalation, and auditability instead of claiming perfect detection.

## Reporting

Do not open a public issue containing secrets, private data, or an exploitable production detail. Use the private reporting channel provided by the repository owner.
