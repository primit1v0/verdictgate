# Security policy

## Supported versions

| Version | Supported |
|---|---|
| Latest `main` | Yes |
| Older snapshots | No |

Mini is a reference implementation; it does not enforce execution or
authenticate approval. Treat findings about that boundary as product
feedback, and findings that leak data or bypass a stated check as
security reports.

## Reporting a vulnerability

Do not disclose secrets, private data, or exploitable details in public
issues or pull requests.

Use GitHub **private vulnerability reporting** on this repository
(Security tab, Report a vulnerability) when enabled, or the private
channel provided by the repository owner (@primit1v0). Include affected
scope, reproduction steps using synthetic data, expected impact, and any
evidence that can be shared safely.

The owner aims to acknowledge reports within a few days, confirm or
refute with evidence, and credit reporters who want attribution once a
fix is published. Please allow a reasonable fix window before public
disclosure.

## Repository security features

This public repository uses GitHub's free security features where
enabled by the owner: Dependabot alerts and security updates, secret
scanning with push protection, CodeQL code scanning, and private
vulnerability reporting. The owner checklist is in
[docs/SECURITY-SETUP.md](docs/SECURITY-SETUP.md); a feature is only
claimed active there once the owner has enabled and verified it.
