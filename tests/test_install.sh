#!/usr/bin/env bash
# Smoke test for install.sh — run with a temp HOME.
# Invoked by pytest (tests/test_install.py) and CI.
set -euo pipefail
cd "$(dirname "$0")/.."

# Discover every skill directory in the bundle dynamically
SKILLS=()
for _d in skills/*/; do
  [[ -d "$_d" ]] || continue
  _name="${_d%/}"
  SKILLS+=("${_name##*/}")
done
test "${#SKILLS[@]}" -gt 0 || { echo "FAIL no skills found under skills/"; exit 1; }

TMP=$(mktemp -d)
TMP2=$(mktemp -d)
trap 'rm -rf "$TMP" "$TMP2"' EXIT

bash install.sh --home "$TMP" --agent claude >/dev/null
# bundle: every skills/* directory installs, not just hoi4-modding
for s in "${SKILLS[@]}"; do
  test -f "$TMP/.claude/skills/$s/SKILL.md" || { echo "FAIL claude missing $s/SKILL.md"; exit 1; }
done
test -f "$TMP/.claude/skills/hoi4-modding/references/events.md"
test -f "$TMP/.claude/skills/hoi4-planning/references/plan-template.md"
test -f "$TMP/.claude/skills/hoi4-ideation/references/slot-playbook.md"

# --dest installs wherever told, no agent detection needed
bash install.sh --dest "$TMP/anywhere" >/dev/null
for s in "${SKILLS[@]}"; do
  test -f "$TMP/anywhere/$s/SKILL.md" || { echo "FAIL dest missing $s/SKILL.md"; exit 1; }
done

# idempotent: second run succeeds and reports already installed
out=$(bash install.sh --home "$TMP" --agent claude)
echo "$out" | grep -q "already installed"

echo "install.sh smoke test OK"

# ---- installer v2 flags ----
LIST=$(bash install.sh --home "$TMP" --list)
echo "$LIST" | grep -q "claude" && echo "$LIST" | grep -q "zcode"
echo "$LIST" | grep -q "installed$"

# --list --agent filters to that agent
LIST_CLAUDE=$(bash install.sh --home "$TMP" --list --agent claude)
echo "$LIST_CLAUDE" | grep -q "^claude "
! echo "$LIST_CLAUDE" | grep -q "^gemini "

# unknown --agent exits 2 on list and uninstall
set +e
bash install.sh --home "$TMP" --list --agent nonexistent >/dev/null 2>&1
rc_list=$?
bash install.sh --home "$TMP" --uninstall --agent nonexistent >/dev/null 2>&1
rc_uninst=$?
set -e
test "$rc_list" -eq 2 || { echo "FAIL unknown agent on list returned $rc_list"; exit 1; }
test "$rc_uninst" -eq 2 || { echo "FAIL unknown agent on uninstall returned $rc_uninst"; exit 1; }

# dry-run must not touch the filesystem
bash install.sh --home "$TMP2" --agent gemini --dry-run >/dev/null
test ! -d "$TMP2" && echo "dry-run clean"

# update = install over existing (idempotent, refreshes content)
echo "STALE" >> "$TMP/.claude/skills/hoi4-modding/SKILL.md"
bash install.sh --home "$TMP" --agent claude >/dev/null
grep -q "STALE" "$TMP/.claude/skills/hoi4-modding/SKILL.md" && exit 1 || true
grep -q "HOI4 Modding Skill" "$TMP/.claude/skills/hoi4-modding/SKILL.md"

# uninstall removes only the skill dir it owns, leaves the agent dir
bash install.sh --home "$TMP" --agent claude --uninstall >/dev/null
for s in "${SKILLS[@]}"; do
  test ! -d "$TMP/.claude/skills/$s" || { echo "FAIL claude $s survived"; exit 1; }
done
test -d "$TMP/.claude/skills"
echo "installer v2 smoke OK"


# ---- audit fix: manifest ownership + scoped uninstall ----
bash install.sh --home "$TMP" --agent claude >/dev/null
bash install.sh --home "$TMP" --agent gemini >/dev/null
for s in "${SKILLS[@]}"; do
  test -f "$TMP/.claude/skills/$s/.hoi4-installer.json" || { echo "FAIL claude $s manifest missing"; exit 1; }
done
# manifest stamps bundle version and gameVersion when metadata.json is present
if [[ -f "metadata.json" ]]; then
  grep -q '"version"' "$TMP/.claude/skills/hoi4-modding/.hoi4-installer.json" || { echo "FAIL manifest missing version"; exit 1; }
  grep -q '"gameVersion"' "$TMP/.claude/skills/hoi4-modding/.hoi4-installer.json" || { echo "FAIL manifest missing gameVersion"; exit 1; }
fi

# uninstall --agent claude removes ONLY claude; gemini untouched
bash install.sh --home "$TMP" --agent claude --uninstall >/dev/null
for s in "${SKILLS[@]}"; do
  test -d "$TMP/.gemini/skills/$s" || { echo "FAIL gemini $s removed"; exit 1; }
  test ! -d "$TMP/.claude/skills/$s" || { echo "FAIL claude $s survived"; exit 1; }
done

# foreign dir (no installer manifest) is never wiped, and --list marks it foreign
mkdir -p "$TMP/.cursor/skills/hoi4-modding"
echo "USER" > "$TMP/.cursor/skills/hoi4-modding/user_file.txt"
LIST_CURSOR=$(bash install.sh --home "$TMP" --list --agent cursor)
echo "$LIST_CURSOR" | grep -q "installed (foreign)" || { echo "FAIL foreign dir not flagged in --list"; exit 1; }
bash install.sh --home "$TMP" --agent cursor --uninstall >/dev/null
test -f "$TMP/.cursor/skills/hoi4-modding/user_file.txt"   || { echo "FAIL foreign dir wiped"; exit 1; }

# --force replaces foreign dirs explicitly
bash install.sh --home "$TMP" --agent cursor --force >/dev/null
for s in "${SKILLS[@]}"; do
  test -f "$TMP/.cursor/skills/$s/.hoi4-installer.json" || { echo "FAIL force install of $s missing"; exit 1; }
done

# dry-run does not touch anything
bash install.sh --home "$TMP" --agent codex --dry-run >/dev/null
for s in "${SKILLS[@]}"; do
  test ! -d "$TMP/.codex/skills/$s" || { echo "FAIL dry-run installed $s"; exit 1; }
done

echo "uninstall scoping + manifest OK"
