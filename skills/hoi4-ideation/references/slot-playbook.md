# Slot playbook — variant prompts per game system

Load this when generating ideation variants. Each section gives prompts
for varying one axis at a time, the field/effect names to verify in
`extracted/<version>/*.json` or the sibling reference before promising
them, and the usual first-release cost driver. Nothing here asserts
runtime semantics — confirm them in the linked sibling reference, or
carry the concept as `[unverified]`.

## National focus trees

Sibling: [national-focus.md](../../hoi4-modding/references/national-focus.md)

- Prompts: new branch on an existing vanilla tree; alternate-history
  path diverging at a dated focus; shared tree for a tag group; short
  "crisis" tree gated by an event or decision.
- Verify: focus fields you intend to use (`cost`, `prerequisite`,
  `mutually_exclusive`, `available`, `completion_reward`), and that
  prerequisite targets exist.
- Cost driver: number of focuses × localisation keys; grid layout if a
  new tree (vs. extending an existing one).

## Decisions and missions

Sibling: [decisions.md](../../hoi4-modding/references/decisions.md)

- Prompts: one-shot decision with a cooldown; mission with a timeout
  and a success/failure resolution; category-politics decisions that
  shift an idea/BoP balance; decisions gated on a focus or event chain.
- Verify: decision fields (`available`, `visible`, `activation`,
  `cost`, `days_remove`, `days_re_enable`, mission grammar) and the
  effects named in `complete_effect`.
- Cost driver: AI `ai_will_do` weights if the AI must use them;
  `days_remove`/`days_re_enable` re-enable loops.

## MIOs (military industrial organizations)

Sibling: [mio.md](../../hoi4-modding/references/mio.md)

- Prompts: new design company for an equipment type; trait/policy angle
  on an existing niche; company gated by ideology, year, or a focus.
- Verify: organization fields (`allowed`, `visible`, `available`,
  `equipment_type`, `research_categories`, `task_capacity`) and any
  DLC gating the sibling reference documents.
- Cost driver: traits/policies count; localisation for company, traits
  and policies.

## Special projects

Sibling: [special-projects.md](../../hoi4-modding/references/special-projects.md)

- Prompts: project type with a specialization tree; prototype reward
  variants; project gated by a research facility or a prior focus.
- Verify: project-type fields, specialization prerequisites, and the
  reward effects against the extracted JSON.
- Cost driver: specialization depth; reward effect variety.

## Balance of Power

Sibling: [balance-of-power.md](../../hoi4-modding/references/balance-of-power.md)

- Prompts: two-sided tug-of-war (court vs. reformers, army vs. party);
  band thresholds as decision/event triggers; static modifiers per band.
- Verify: band/side definitions and the effect/trigger surface in the
  extracted JSON before promising band-change behaviour.
- Cost driver: band count × modifier definitions × localisation.

## Raids

Sibling: [raids.md](../../hoi4-modding/references/raids.md)

- Prompts: new raid category/type for an existing target class;
  raid chain gated by technology or an operation.
- Verify: category/type database fields and target/scope requirements
  in the sibling reference and extracted JSON.
- Cost driver: entity/icon assets if custom types are introduced.

## Intelligence operations

Sibling: [operations.md](../../hoi4-modding/references/operations.md)

- Prompts: operation phase chain for a target pool; operation gated by
  agency upgrades; token-driven branching.
- Verify: operation fields and the FROM/target scope contract in the
  sibling reference; upgrade prerequisites.
- Cost driver: phases × localisation; AI usage if operations must fire
  without the player.

## Ideas, national spirits and modifiers

Sibling: [ideas-and-modifiers.md](../../hoi4-modding/references/ideas-and-modifiers.md)

- Prompts: national spirit with an availability window; law-slot idea;
  timed idea granted by event/decision; dynamic modifier driven by a
  variable.
- Verify: modifier names against `extracted/<version>/modifiers.json`
  (unknown modifier names are a silent-failure risk — see the sibling
  reference), and idea slot/category placement.
- Cost driver: modifier count; category/slot edits touch shared files.

## Events and event chains

Sibling: [events.md](../../hoi4-modding/references/events.md)

- Prompts: chain with a hidden intermediate; option-gated follow-ups;
  news event reacting to a world state change.
- Verify: event fields/types and that every fired target id exists
  (dangling targets are detectable with the sibling `chain_map.py`).
- Cost driver: options × localisation; chain depth.

## Characters and AI strategy

Siblings: [characters.md](../../hoi4-modding/references/characters.md),
[ai-strategy.md](../../hoi4-modding/references/ai-strategy.md)

- Prompts: leader/advisor/commander set for a tag or ideology;
  ai_strategy plan that makes the AI pursue the new tree/decisions.
- Verify: character role blocks and recruitment path; strategy fields
  the AI actually reads — "the AI will use it" is `[unverified]` until
  checked against the sibling reference.
- Cost driver: portraits (art) and plan count.
