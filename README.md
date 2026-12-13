# TRTT-Python-100

**Purpose:** a practical Python engineering and learning repository built around small, tested, reusable examples.

## Current foundation

- A standard-library-only text validation module in `src/trtt_python_100/text.py`
- Unit tests using Python's built-in `unittest` framework
- A first lesson on safe text input normalization
- Pull-request CI for bytecode compilation and unit tests
- Security and contribution policies

## Quick start

Python 3.11 or newer is recommended.

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
python -m compileall -q src tests
```

## First reusable utility

`normalize_text(value)` validates that input is a string, applies Unicode NFC normalization, normalizes line endings, trims outer whitespace, and collapses repeated horizontal whitespace without removing intentional line breaks.

`require_non_empty_text(value)` applies the same normalization and raises `ValueError` when the result is empty.

## Repository quality

See [SECURITY.md](SECURITY.md) and [CONTRIBUTING.md](CONTRIBUTING.md). CI runs on pull requests and pushes to `main`. CI success is evidence for the checks in that workflow only; it is not a security certification or proof of production deployment.

---

## Copyright — 2027

© 2027 TRTT VOYAGE. All rights reserved for original TRTT Voyage materials in this repository. Third-party materials remain subject to their respective copyrights, licences, and attribution requirements.

---

## TRTT Voyage Cosmic GitOps Crown

<p align="center"><a href="https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS/blob/main/TRTT%20Voyage_%20Cosmic%20GitOps%20Crown.png"><img src="https://raw.githubusercontent.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS/main/TRTT%20Voyage_%20Cosmic%20GitOps%20Crown.png" alt="TRTT Voyage Cosmic GitOps Crown — master brand reference" width="720" /></a></p>

**TRTT Voyage — Brotherhood • Vision • Innovation • Truth**  
**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**

### Six Operational Hubs

| Hub | Canonical repository | Responsibility |
|---|---|---|
| Governance | [TheRules](https://github.com/TRTT-VOYAGE/TheRules) | Ownership, policy, privacy, security and evidence |
| AI Factory / GitOps | [DR-DK-SOVEREIGN-AI-OS](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS) | Inventory orchestration, quality gates, tests and PR preparation |
| CRM Product | [TRTT-CLIENTFLOW](https://github.com/TRTT-VOYAGE/TRTT-CLIENTFLOW) | CRM product runtime, workflows and data contracts |
| Publishing | [TRTT-Voyage-Publishing-Website](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website) | Editorial, SEO and publishing handoff |
| Blogger Theme | [TRTTVOYAG-BLOG-THEME-DESIGH-TEST-AND-DAILY-UPDATE-CENTER](https://github.com/TRTT-VOYAGE/TRTTVOYAG-BLOG-THEME-DESIGH-TEST-AND-DAILY-UPDATE-CENTER) | Blogger XML, design system, responsive layout and assets |
| Registry / Discovery | [GitHub-SEO-Spider-Web-](https://github.com/TRTT-VOYAGE/GitHub-SEO-Spider-Web-) | Public repository catalogue, discovery and verified status links |

These links provide portfolio navigation only. They do not, by themselves, prove a runtime integration, data flow, deployment or automated connection. This repository retains its own purpose, source history, licence, technical boundaries and maintenance status.
