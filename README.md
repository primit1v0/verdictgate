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

Need the powerful edition for real production use? Pro / Premium is
available separately from the repository owner. Direct-message the
owner on GitHub (@primit1v0) to ask about the powerful repository,
pricing, and access. Payment and delivery are arranged directly with
the owner; the Pro / Premium code is not in this Mini repository.

## Documentation

- [Product](docs/PRODUCT.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Security model](docs/SECURITY.md)
- [Contributing](CONTRIBUTING.md)
- [Repository boundary](docs/REPOSITORY.md)

## License

MIT. See [LICENSE](LICENSE).
