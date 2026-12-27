# Proposed labels

Triage labels for issues and pull requests in this repository. The
maintainer creates these in the repository settings; issue templates
reference default GitHub labels (`bug`, `enhancement`, `question`)
plus `idea`; a label that does not exist yet is ignored by GitHub until
the maintainer creates it, so create `idea` first (see
[SECURITY-SETUP.md](SECURITY-SETUP.md) for the owner checklist).

| Label | Color | Meaning |
|---|---|---|
| `idea` | `#d876e3` | Early proposal from a user; development material for Mini and related AgentGate work |
| `bug` | `#d73a4a` | Reproducible defect in Mini |
| `enhancement` | `#a2eeef` | Concrete feature request for Mini |
| `documentation` | `#0075ca` | Docs, examples, or clarity fixes |
| `good first issue` | `#7057ff` | Small, well-scoped starter task |
| `help wanted` | `#008672` | Maintainer welcomes an external PR |
| `needs-evidence` | `#fbca04` | Waiting for reproduction, data, or a clearer problem statement |
| `pro-premium-interest` | `#5319e7` | Interest in the paid editions; owner follows up privately, no paid details in public |
| `wontfix` | `#ffffff` | Out of Mini scope or declined, with a reason in the thread |

Rules:

- `idea` issues are read as input for future development. Using an idea
  follows the contribution license in
  [CONTRIBUTING.md](../CONTRIBUTING.md): MIT inbound = outbound,
  attribution as the license requires, and no rights to Pro/Premium are
  granted by contributing.
- Never label or discuss exploitable security findings in public; see
  [SECURITY.md](../SECURITY.md).
