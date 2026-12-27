# AgentGate Mini

**A small decision gate for AI agents, before consequential action.**

AgentGate Mini is the free public edition. It demonstrates a simple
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

Run the tests:

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## Pro / Premium

Mini shows the idea. Pro is the paid edition for teams that run AI
agents in real work and need stronger control, memory, and confidence
before consequential action. Premium is a further edition in
preparation; it is not yet available.

| Edition | For | What you get |
|---|---|---|
| **Mini** (this repo, free, MIT) | Learning and trying the idea | A clear verdict on one request, with evidence and human approval |
| **Pro** (paid, separate repo) | Teams that need records they can trust | Everything in Mini, plus a memory of past decisions and protection against repeated mistakes |
| **Premium** (paid, separate repo, in preparation, not yet available) | Production use at scale | Planned: everything in Pro, plus stronger enforcement when agents act in live systems |

Details of the paid editions are shared privately with buyers, not in
this public repository. To ask about Pro pricing and access, or to
register interest in Premium, contact the owner through GitHub
(@primit1v0). Payment and delivery for available editions are
arranged directly with the owner; Premium is not yet available for
purchase or delivery.

## Documentation

- [Product](docs/PRODUCT.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Security model](docs/SECURITY.md)
- [Contributing](CONTRIBUTING.md)
- [Repository boundary](docs/REPOSITORY.md)

## License

MIT. See [LICENSE](LICENSE).
