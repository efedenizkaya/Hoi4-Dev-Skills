# Review report skeleton — HOI4 mod candidate

Copy this file into the PR, issue, or review thread and fill every
section. Conventions follow the bundle's review skill: findings are
labelled `definite` / `probable` / `heuristic` / `intentional`
(canonical definitions in the domain
[SKILL.md](../../hoi4-modding/SKILL.md) "Working agreement"), grouped
by blast radius, and every finding carries file:line plus the evidence
lane behind it. No section may claim game-verified behaviour from
static-only evidence.

---

# Review: <mod name / PR title>

- Candidate: `<path>` at <commit/diff range, or "working tree as of
  <date>">
- Review scope: <whole mod | diff + referenced ids (list them)>
- Game version checked against: `extracted/<version>/` (extracted on
  <date>; or `[unverified]` — no extracted data)
- Lanes run: <1 static lint | 2 log triage | 3 game run — name what
  actually ran; "static-only" must be explicit>

## Intake snapshot (first-use discovery)

- Descriptor pair: `<mod>.mod` + `descriptor.mod` — name `<…>`, tags
  `<…>`, `supported_version="<…>"`, `replace_path=<none|…>`
- Id prefix / namespace convention: `<prefix>` (events `add_namespace`
  declared: <yes/no/not applicable>)
- Localisation: languages `<…>`, BOM state `<all UTF-8 BOM | findings
  below>`
- Load-order risks: <additive filenames | whole-file vanilla
  replacements listed under Findings §1 | `replace_path` use>

## Verdict

<One paragraph: blocking `definite` findings count, accepted warnings,
and the test gaps that prevent a stronger verdict. A diff-scoped
review must not read as a whole-mod verdict.>

## Tool output summary

```text
validate.py  --data extracted/<version>: <n errors / n warnings>,
  top rules: <rule>: <count>, …
doctor.py    --mod <dir>: <verdict line as printed by the tool>
error_triage.py --against baseline.log: <net delta, or "not run">
other: <chain_map / focus_map / override_audit / compat / loc_report
  — name each tool actually run and its headline result>
```

## Findings (blast-radius order)

### 1. Descriptor and load order

- [ ] Checked — no defect established. Test gap: <…>
- Or, per finding:

```text
<file>:<line> — [<classification>] <rule/short title>
  Breaks: <what the player/game sees go wrong, one sentence>
  Fix: <concrete change, or the check that would settle it>
  Evidence: <lane + tool rule / log class / "not run — pattern only">
```

### 2. Scope flow

- [ ] Checked — no defect established. Test gap: <…>

### 3. Effect/trigger/modifier names (vs `extracted/<version>`)

- [ ] Checked — no defect established. Test gap: <…>

### 4. Localisation keys, BOM, encoding

- [ ] Checked — no defect established. Test gap: <…>

### 5. GFX references

- [ ] Checked — no defect established. Test gap: <…>

### 6. Focus / decision / event graph integrity

- [ ] Checked — no defect established. Test gap: <…>

### 7. Performance traps

- [ ] Checked — no defect established. Test gap: <profiler run not
  done, hourly cost unmeasured, …>

## Intentional / accepted (not defects)

- `<file>:<line>` — vanilla override (`vanilla-event-override`
  warning) / deliberate `<prefix-filename | replace_path | …>`:
  rationale <author's stated intent, or "intent unstated — patch
  exposure noted">

## Warnings triaged but not blocking

- `<rule>` × <n>: accepted because <reason>, or carried to the fix
  lane as `probable` finding §<n>.

## Remaining test gaps

- [ ] Lane 3: user game run with `-debug`; compare
  `error_triage.py --against baseline.log` before any runtime claim
- [ ] Companion mods not checked: <none | list — playset behaviour
  unestablished>
- [ ] <any area where no lane could run: missing extracted data, no
  game dir, unreadable log, …>

## Fix-lane hand-off (nothing applied by this review)

- Findings for `hoi4-modding`: §<…>, §<…> (enter only on request)
- Release gate: hand this report to `hoi4-release` once blocking
  findings are resolved; the release checklist re-runs the tools.
