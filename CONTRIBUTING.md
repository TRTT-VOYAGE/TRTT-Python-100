# Contributing

## Project Scope

TRTT-Python-100 is the Python engineering and learning repository. Contributions should include a clear learning or engineering purpose, runnable code where applicable, and tests for changed behavior.

## Development Setup

This initial foundation uses only the Python standard library. Python 3.11 or newer is recommended.

Run the test suite from the repository root:

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

Compile all source and test modules:

```bash
python -m compileall -q src tests
```

## Contribution Workflow

1. Create a feature branch from `main`.
2. Keep changes focused and explain the intended behavior.
3. Add or update unit tests for behavior changes.
4. Avoid unnecessary runtime dependencies.
5. Check `git diff --check` and inspect the complete diff.
6. Open a pull request with exact test commands and results.
7. Do not merge, publish, deploy, or change repository settings without owner approval.

Never commit credentials, private keys, tokens, personal data, or local environment files.
