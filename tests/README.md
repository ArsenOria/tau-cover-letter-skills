# Verification

From the repository root, run Python 3.9 or newer.

```sh
python3 -m unittest discover -s tests -v
python3 .github/scripts/validate_repo.py
```

The Python suite checks both command-line entry points, evidence order, target checks, changed wording, missing evidence IDs and malformed input. The validator runs the exact-output evals.

- Cover letter draft [prompt](cover-letter-draft/prompt.md), [expected output](cover-letter-draft/expected.md) and [installed run](cover-letter-draft/runs.md).
- Evidence audit [prompt](cover-letter-evidence-audit/prompt.md), [expected output](cover-letter-evidence-audit/expected.md) and [installed run](cover-letter-evidence-audit/runs.md).
