# VerdictGate Mini

[![CI](https://github.com/primit1v0/verdictgate/actions/workflows/ci.yml/badge.svg)](https://github.com/primit1v0/verdictgate/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Contributions welcome](https://img.shields.io/badge/contributions-welcome-brightgreen.svg)](CONTRIBUTING.md)

**A small decision gate for AI agents, before consequential action.**

VerdictGate Mini is the free public edition of AgentGate (the Python
package is named `agentgate`). It demonstrates a simple
decision contract: a request is reviewed against policy, evidence, and
human approval, and returns a clear verdict.

> Status: public reference implementation, MIT licensed. It does not
> enforce execution, verify evidence authenticity, authenticate human
> approval, or persist records for you.

## What Mini includes

- **Review before action** — consequential requests are not trusted alone.
- **Evidence, not claims** — decisions reference checkable inputs.
- **Human authority** — people keep approval and escalation control.
- **Clear verdicts** — `PASS`, `FIX`, or `ESCALATE`.

This repository does not contain proprietary operating procedures,
prompts, credentials, customer data, or production configuration.

## Quick start

```python
from agentgate import ActionRequest, Evidence, Policy, evaluate

request = ActionRequest(
    action="deploy.release",
    risk="high",
    evidence=(Evidence(source="ci", reference="run-123", verified=True),),
    human_approved=True,
)
decision = evaluate(request, Policy())
print(decision.verdict)  # PASS
```

From a source checkout, run examples and tests with `PYTHONPATH=src`:

```bash
PYTHONPATH=src python3 -c "from agentgate import evaluate; print(evaluate)"
```

Run the tests:

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## Pro / Premium

Mini shows the idea. Pro is the paid edition for teams that run AI
agents in real work and need stronger control, memory, and confidence
before consequential action. Premium is the full production edition, available now directly from
the owner. It is in early production: available and running, and
actively debugged and refined with buyer feedback. Expect iteration;
feedback from buyers is welcome privately with the owner.

| Edition | For | What you get |
|---|---|---|
| **Mini** (this repo, free, MIT) | Learning and trying the idea | A clear verdict on one request, with evidence and human approval |
| **Pro** (paid, separate repo) | Teams that need records they can trust | Everything in Mini, plus a memory of past decisions and protection against repeated mistakes |
| **Premium** (paid, separate delivery, available now) | Production use at scale | Everything in Pro, plus the complete production edition; details shared privately with buyers |

The paid editions are designed to sit alongside agentic frameworks in
general; discuss your stack and integration fit with the owner before
purchase so expectations are clear. Details of the paid editions are
shared privately with buyers, not in this public repository. To ask about Pro or Premium pricing and
access, contact the owner through GitHub (@primit1v0). Price is quoted
by the owner per buyer; payment and delivery are arranged directly
with the owner.

## Contribute

Mini is open for contributions. Anyone may open an
[issue](https://github.com/primit1v0/verdictgate/issues) — bug reports,
feature requests, and early ideas are all welcome — or send a pull
request. User ideas are development material for Mini and for related
AgentGate work.

Contributions are licensed under this repository's MIT license
(inbound = outbound), so the owner may use them, with attribution as the
license requires, to develop this project and related products.
Contributing does not grant rights to the paid Pro/Premium editions.
See [CONTRIBUTING.md](CONTRIBUTING.md) for how to start, the
[proposed labels](docs/LABELS.md), and the
[code of conduct](CODE_OF_CONDUCT.md).

## Documentation

- [Product](docs/PRODUCT.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Security model](docs/SECURITY.md)
- [Contributing](CONTRIBUTING.md)
- [Repository boundary](docs/REPOSITORY.md)

## License

MIT. See [LICENSE](LICENSE).
