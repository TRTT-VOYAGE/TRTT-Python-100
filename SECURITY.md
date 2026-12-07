# Security Policy

## Supported Scope

This repository supports the Python learning materials, source code, tests, and GitHub Actions workflows maintained here.

## Reporting a Vulnerability

Do not publish exploit details, credentials, private data, or an unpatched vulnerability in a public issue or pull request.

Use GitHub's private vulnerability reporting feature when enabled. If it is unavailable, contact the repository owner through a private GitHub channel. Include the affected path and commit, impact, safe reproduction steps, and a proposed mitigation when possible.

Never send passwords, access tokens, private keys, recovery codes, or production secrets in chat, issues, commits, or pull requests.

## Secure Development Requirements

- Validate external input at the boundary and fail clearly on invalid types or values.
- Do not use `eval`, `exec`, shell interpolation, or unsafe deserialization for untrusted input.
- Do not log secrets or personal data.
- Keep runtime dependencies minimal and review new dependencies before adding them.
- Give CI read-only repository permissions unless a job has a documented need for more.
- Pin third-party GitHub Actions to reviewed immutable commit SHAs.

## Disclosure

Please allow the owner time to investigate and prepare a fix before public disclosure. No response-time or remediation-time guarantee is implied.
