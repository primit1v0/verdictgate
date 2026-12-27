# Owner security setup checklist (free tier)

For the repository owner (@primit1v0). This repository is public, so the
features below are available on GitHub's free plan for public
repositories. A feature is **not** active until its box is checked and
verified in the GitHub UI; do not claim otherwise.

## Already in the repository

- [x] `SECURITY.md` reporting policy.
- [x] Dependabot version updates for `pip` and `github-actions`
      (`.github/dependabot.yml`).
- [x] CI test, compile, and public-boundary secret-pattern scan
      (`.github/workflows/ci.yml`).
- [ ] CodeQL workflow prepared locally at `.github/workflows/codeql.yml`.
      The automation app cannot push workflow files, so the owner adds
      this file manually (Add file, Create new file, paste the prepared
      content) or enables CodeQL default setup below instead. Pick one,
      not both. The prepared content is reproduced at the end of this
      file so it can be copied from the public repository.

## Owner clicks in GitHub Settings (free for public repos)

Settings, Code security and analysis:

- [ ] **Dependabot alerts** — Enable.
- [ ] **Dependabot security updates** — Enable.
- [ ] **Secret scanning** — Enable.
- [ ] **Push protection** (under secret scanning) — Enable.
- [ ] **Code scanning** — Set up CodeQL default setup, or add the
      prepared `codeql.yml` manually; verify a first analysis run
      completes under the Security tab.
- [ ] **Private vulnerability reporting** — Enable, then verify
      Security, Report a vulnerability is visible to non-collaborators.

Settings, Branches, Add branch protection rule for `main`
(free for public repositories):

- [ ] Require a pull request before merging (1 approval).
- [ ] Require status checks to pass: the CI `test` check (and CodeQL
      once it runs).
- [ ] Require branches to be up to date before merging.
- [ ] Block force pushes and branch deletion.
- [ ] Do not allow bypassing the above, except the owner for emergency
      fixes, recorded in the commit message.

Settings, Labels:

- [ ] Create the `idea` label (`#d876e3`) and the other labels in
      [LABELS.md](LABELS.md) so issue templates triage correctly.

## Verify, then claim

After enabling each item, open the Security tab and confirm it shows as
enabled with a first result (alert list, scan run, or reporting form).
Only then update this checklist in a commit. Anything that turns out to
require a paid plan stays unchecked and is reported as not enabled.

## Prepared CodeQL workflow (copy to `.github/workflows/codeql.yml`)

```yaml
name: CodeQL

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
  schedule:
    - cron: "27 3 * * 1"

permissions:
  contents: read
  security-events: write

jobs:
  analyze:
    name: Analyze (python)
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: github/codeql-action/init@v3
        with:
          languages: python
      - uses: github/codeql-action/analyze@v3
```
