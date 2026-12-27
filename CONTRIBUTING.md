# Contributing

AgentGate Mini is a public MIT reference implementation. Contributions are welcome through pull requests.

## Rules

1. Keep changes scoped and evidence-based.
2. Do not commit secrets, private data, production configuration, or proprietary operating procedures.
3. Add or update tests for behavior changes.
4. Run the test suite before requesting review.
5. Use clear commit messages.

## Local checks

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
python3 -m compileall -q src tests
```
