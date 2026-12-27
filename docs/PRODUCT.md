# Product

## One sentence

VerdictGate Mini helps solo builders review AI agent requests against policy, evidence, and human approval before consequential action.

## Users

- Solo builders shipping with AI agents.
- Small teams automating code, research, operations, content, or transactions.
- Reviewers who need evidence before approving consequential work.

## Problem

Agents are useful because they act. They are risky for the same reason. A single injected instruction, unverified extension, stale fact, or missing approval can turn automation into damage.

## Product promise

A request should not proceed without:

1. a defined request;
2. review against policy;
3. evidence that can be checked;
4. human approval where risk requires it;
5. a recorded verdict and reason.

## Verdicts

| Verdict | Meaning |
|---|---|
| `PASS` | The request may proceed within its approved scope. |
| `FIX` | The request is incomplete or unsafe until specified issues are resolved. |
| `ESCALATE` | A human decision is required before proceeding. |

## Non-goals

AgentGate is not a wallet, fund custodian, token product, autonomous replacement for human judgment, or substitute for an independent security audit.

## Implementation boundary

The reference package demonstrates the decision contract. Advanced production capabilities are part of the separate Pro edition (Premium is in preparation and not yet available), not features claimed by this Mini package.
