# Contributing

Forks and pull requests are welcome.

The full contributor guide lives in
[docs/CONTRIBUTING.md](docs/CONTRIBUTING.md): the grounded-claims rule
(`CLAIM(<id>)` markers backed by rows in
[docs/claims-register.md](docs/claims-register.md)), development setup,
house rules, and the fork/PR flow. Read that first; this file is only
the short pointer GitHub surfaces at the repository root.

Repo conventions in brief (details in the guide and in
[AGENTS.md](AGENTS.md)):

- Every hard claim about game behaviour carries a `CLAIM(<id>)` marker
  and a claims-register row citing a source (`game-doc`, `game-file`,
  `log`, or `tool`), or is marked `**unverified**` — never asserted
  from memory.
- Tools are Python 3.10+ stdlib only at runtime; tests come with code
  changes and the suite is the review gate.
- Nothing game-derived is ever committed (`extracted/` is git-ignored).
- Finding labels follow the `hoi4-modding` skill's working agreement:
  `definite` / `probable` / `heuristic` / `intentional`.

Before opening a PR, run the gates:

```bash
pip install -r requirements-dev.txt
python -m pytest -q
python -m ruff check tools skills/hoi4-modding/scripts mcp-server tests
python tools/stale_check.py
```

Please also keep behaviour respectful and constructive — see
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
