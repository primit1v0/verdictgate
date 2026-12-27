# Contributing to VerdictGate Mini

VerdictGate Mini is open for contributions. Anyone may open an issue or a
pull request (PR): bug reports, feature requests, ideas, documentation
fixes, tests, and code are all welcome. Ideas from users are development
material for this project and for the owner's related AgentGate work.

You do not need permission to start. For a large change, open an issue
first so the scope can be agreed before you spend time on code.

## Ways to contribute

- **Bug report** — use the Bug report issue template. Synthetic data
  only; never include secrets or private information.
- **Feature request** — use the Feature request issue template. Describe
  the problem first, then the outcome you want.
- **Idea** — use the Idea issue template for early proposals that are not
  yet a concrete feature. Half-formed ideas are welcome; say what problem
  you see and who it affects.
- **Pull request** — fork the repository, make a scoped change on a
  branch, run the local checks, and open a PR using the PR template.
- **Documentation and examples** — clarity fixes are real contributions.
- **Question** — use the Question issue template. Blank issues are
  disabled so every report carries the context triage needs.

Security findings are the one exception: do not open a public issue for
an exploitable problem. Follow [SECURITY.md](SECURITY.md) instead.

## Scope boundary

This repository is the Mini edition: a small, MIT-licensed decision gate
that returns `PASS`, `FIX`, or `ESCALATE` for one request, with evidence
and human approval. Contributions should keep Mini small and clear.

Do not add to this repository:

- secrets, credentials, private data, or production configuration;
- proprietary operating procedures or customer material;
- code copied from any paid or proprietary edition.

## License of contributions

By submitting a contribution (code, documentation, tests, or an idea in
an issue or PR), you agree that:

1. Your contribution is licensed under the same MIT license as this
   repository (inbound = outbound). You keep your copyright; you grant
   everyone, including the repository owner, the MIT rights to use,
   copy, modify, merge, publish, distribute, sublicense, and sell it,
   with attribution preserved as the license requires.
2. The owner may use ideas and contributions from issues and PRs to
   develop this project and related AgentGate products, including paid
   Pro/Premium editions, under those MIT rights and with attribution
   where the license requires it.
3. Contributing does **not** grant you any rights to the paid
   Pro/Premium editions, their code, or a free license, discount, or
   payment, unless the owner agrees to that separately in writing.
4. Only submit work you have the right to license this way. Do not paste
   code or text from proprietary sources.

Attribution: merged contributors are recorded in [NOTICE.md](NOTICE.md)
so MIT copyright and permission notices travel with the code, including
into related products. For ideas, attribution is best-effort (an idea
itself may not be copyrightable); code contributions keep their full MIT
notice. The MIT license does not grant trademark rights to the
VerdictGate or AgentGate names.

Opening an issue or PR does not guarantee it will be merged or
implemented. The maintainer may close, defer, or reshape proposals to
keep Mini coherent, and will try to explain why.

## Pull request rules

1. Keep changes scoped and evidence-based; one concern per PR.
2. Add or update tests for behavior changes.
3. Run the local checks below before requesting review; CI must pass.
4. Use clear commit messages. GPG-signed commits are appreciated but not
   required from external contributors.
5. Fill in the PR template, including the license confirmation.

## Local checks

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
python3 -m compileall -q src tests
```

## Review expectations

- Triage aims to label new issues within a few days; `idea` and
  `needs-evidence` issues may stay open as development material.
- A "large change" is anything that changes the verdict contract, adds a
  dependency, or touches more than one module — open an issue first.
- New contributors: start from issues labelled `good first issue`.
- PRs need green CI and maintainer review before merge; direct pushes
  are not the contribution path. Branch protection for `main` is on
  the owner checklist in docs/SECURITY-SETUP.md and is not claimed
  active until the owner enables and verifies it.

## Labels

Issues and PRs are triaged with the labels proposed in
[docs/LABELS.md](docs/LABELS.md), including `idea` for early proposals
that feed future development.

## Code of conduct

Participation is governed by [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
Be direct, respectful, and evidence-based.
