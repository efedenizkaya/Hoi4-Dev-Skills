## What changed

<!-- One paragraph: what and why. Reference files touched, tool rules added. -->

## Claim verification

<!-- Every claim (CLAIM(id)) you added, changed, or re-verified. Delete rows that don't apply. -->

| Claim ID | Change | Source (game-doc / game-file / log / tool) | Game version checked |
|---|---|---|---|

## Checklist

- [ ] `python -m pytest` green locally
- [ ] `ruff check tools skills/hoi4-modding/scripts mcp-server tests` clean
- [ ] `python tools/run_evals.py --evals evals/task-evals.json --self-test` green
- [ ] `python tools/stale_check.py` clean
- [ ] No game-derived content or personal paths committed
- [ ] claims-register.md rows added/updated for every CLAIM marker touched
- [ ] Reference file line limits respected (references < 400, SKILL.md < 500)
