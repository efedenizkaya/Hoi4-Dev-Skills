#!/usr/bin/env bash
# Install every skill in this bundle (every directory under skills/) into
# AI agent skill directories. One stored copy (this repo) is copied out to
# each agent; re-run to update.
#
# Usage:
#   ./install.sh                 # install into every detected agent
#   ./install.sh --agent claude  # only one agent (see AGENTS below)
#   ./install.sh --dest <dir>    # install into <dir>/<skill> for each skill (manual)
#   ./install.sh --home <dir>    # override HOME (for tests / portable use)
#   ./install.sh --list          # show known agents and install state
#   ./install.sh --dry-run       # show what would happen, touch nothing
#   ./install.sh --update        # refresh already-installed copies only
#   ./install.sh --uninstall     # remove the skill dirs this tool created
#   ./install.sh --force         # replace foreign/same-named dirs
#
# Verified on Git Bash (Windows) and Linux; macOS untested.

set -euo pipefail
cd "$(dirname "$0")"

# Every directory under skills/ is one skill in the bundle; adding a
# skill there is enough — the installers pick it up automatically.
SKILL_NAMES=()
SKILL_SRCS=()
for _skill_dir in skills/*/; do
  [[ -d "$_skill_dir" ]] || continue
  _skill_name="${_skill_dir%/}"
  _skill_name="${_skill_name##*/}"
  SKILL_NAMES+=("$_skill_name")
  SKILL_SRCS+=("${_skill_dir%/}")
done
if [[ "${#SKILL_NAMES[@]}" -eq 0 ]]; then
  echo "error: no skill directories found under skills/" >&2
  exit 2
fi

# agent name -> skills dir (relative to HOME)
# NOTE (researched 2026-10-31):
#  - Codex also scans ~/.agents/skills (industry standard) but some
#    versions skip ~/.codex/skills — the zcode entry installs there too.
#  - Copilot's repo-level location is .github/skills/ (see INSTALLATION.md);
#    the personal entry below is correct for cross-project use.
AGENTS=(
  "claude:.claude/skills"
  "zcode:.agents/skills"
  "codex:.codex/skills"
  "cursor:.cursor/skills"
  "gemini:.gemini/skills"
  "opencode:.config/opencode/skills"
  "copilot:.copilot/skills"
)

HOME_OVERRIDE=""
DEST=""
WANT_AGENT=""
MODE="install"
FORCE=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --home) [[ $# -ge 2 ]] || { echo "error: --home requires a value" >&2; exit 2; }
            HOME_OVERRIDE="$2"; shift 2 ;;
    --dest) [[ $# -ge 2 ]] || { echo "error: --dest requires a value" >&2; exit 2; }
            DEST="$2"; shift 2 ;;
    --agent) [[ $# -ge 2 ]] || { echo "error: --agent requires a value" >&2; exit 2; }
            WANT_AGENT="$2"; shift 2 ;;
    --list) MODE="list"; shift ;;
    --dry-run) MODE="dry-run"; shift ;;
    --update) MODE="update"; shift ;;
    --uninstall) MODE="uninstall"; shift ;;
    --force) FORCE=1; shift ;;
    -h|--help) sed -n '2,10p' "$0"; exit 0 ;;
    *) echo "unknown option: $1" >&2; exit 2 ;;
  esac
done

MANIFEST_NAME=".hoi4-installer.json"

read_meta_field() {
  local field="$1"
  [[ -f "metadata.json" ]] || return 0
  sed -n "s/.*\"${field}\"[[:space:]]*:[[:space:]]*\"\([^\"]*\)\".*/\1/p" metadata.json | head -n 1
}

BUNDLE_VERSION="$(read_meta_field version || true)"
GAME_VERSION="$(read_meta_field gameVersion || true)"

is_known_agent() {
  local want="$1"
  local entry name
  for entry in "${AGENTS[@]}"; do
    name="${entry%%:*}"
    [[ "$name" == "$want" ]] && return 0
  done
  return 1
}

validate_agent() {
  [[ -z "$WANT_AGENT" ]] && return 0
  if ! is_known_agent "$WANT_AGENT"; then
    echo "error: unknown agent '$WANT_AGENT' (known: ${AGENTS[*]%%:*})" >&2
    exit 2
  fi
}

reject_escaping_links() {
  # No shipped skill needs a symlink: refuse any symlinked skill root or
  # symlink inside the source tree before copying, so cp -R can never
  # pull outside contents (e.g. credentials) into the installed skill.
  local src="$1"
  if [[ -L "$src" ]]; then
    echo "error: refusing to install symlinked skill directory: $src" >&2
    exit 2
  fi
  local found
  found=$(find "$src" -type l -print -quit)
  if [[ -n "$found" ]]; then
    echo "error: refusing to install $src: contains symlink $found" >&2
    exit 2
  fi
}

is_owned_by_installer() {
  # Ownership = the manifest this installer writes is present in the
  # target skill dir. Foreign/same-named dirs without it are never
  # touched (update or uninstall) unless --force is passed.
  [[ -f "$1/$MANIFEST_NAME" ]]
}

install_one() {
  local skill_src="$1"
  local skill_name="$2"
  local target_dir="$3"
  local target="$target_dir/$skill_name"
  reject_escaping_links "$skill_src"
  if [[ -d "$target" ]] && ! is_owned_by_installer "$target"; then
    if [[ "$FORCE" == "1" ]]; then
      echo "force: replacing foreign dir $target"
    else
      echo "skip: $target exists and is NOT installer-managed (use --force to replace)"
      return
    fi
  fi
  if [[ "$MODE" == "dry-run" ]]; then
    if [[ -d "$target" ]]; then
      echo "would update: $target"
    else
      echo "would install: $target"
    fi
    return
  fi
  if [[ "$MODE" == "update" && ! -d "$target" ]]; then
    return   # update touches only already-installed copies
  fi
  if [[ -d "$target" ]]; then
    echo "already installed: $target (updating)"
    rm -rf "$target"
  fi
  mkdir -p "$target_dir"
  cp -R "$skill_src" "$target"
  local ts manifest
  ts="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
  manifest="{\"tool\": \"hoi4-dev-skills installer\", \"installed_at\": \"${ts}\""
  [[ -n "$BUNDLE_VERSION" ]] && manifest="${manifest}, \"version\": \"${BUNDLE_VERSION}\""
  [[ -n "$GAME_VERSION" ]] && manifest="${manifest}, \"gameVersion\": \"${GAME_VERSION}\""
  manifest="${manifest}}"
  printf '%s\n' "$manifest" > "$target/$MANIFEST_NAME"
  echo "installed: $target"
}

install_to() {
  local target_dir="$1"
  local i
  for i in "${!SKILL_NAMES[@]}"; do
    install_one "${SKILL_SRCS[$i]}" "${SKILL_NAMES[$i]}" "$target_dir"
  done
}

list_agents() {
  local base="${1:-${HOME:?}}"
  local i target
  for entry in "${AGENTS[@]}"; do
    name="${entry%%:*}"; dir="${entry#*:}"
    if [[ -n "$WANT_AGENT" && "$name" != "$WANT_AGENT" ]]; then
      continue
    fi
    for i in "${!SKILL_NAMES[@]}"; do
      target="$base/$dir/${SKILL_NAMES[$i]}"
      if [[ -d "$target" ]]; then
        if is_owned_by_installer "$target"; then
          state="installed"
        else
          state="installed (foreign)"
        fi
      else
        state="not installed"
      fi
      printf '%-10s %-30s %s\n' "$name" "$target" "$state"
    done
  done
}

uninstall_all() {
  local base="${1:?}"
  local removed=0
  local i
  for entry in "${AGENTS[@]}"; do
    name="${entry%%:*}"
    dir="${entry#*:}"
    if [[ -n "$WANT_AGENT" && "$name" != "$WANT_AGENT" ]]; then
      continue   # scope uninstall to the requested agent only
    fi
    for i in "${!SKILL_NAMES[@]}"; do
      local target="$base/$dir/${SKILL_NAMES[$i]}"
      if [[ -d "$target" ]]; then
        if is_owned_by_installer "$target"; then
          rm -rf "$target"
          echo "removed: $target"
          removed=1
        elif [[ "$FORCE" == "1" ]]; then
          rm -rf "$target"
          echo "force-removed foreign dir: $target"
          removed=1
        else
          echo "skip: $target is not installer-managed (use --force to remove)"
        fi
      fi
    done
  done
  [[ "$removed" -eq 1 ]] || echo "nothing to uninstall under $base"
}

validate_agent

if [[ "$MODE" == "list" ]]; then
  list_agents "${HOME_OVERRIDE:-${HOME:-}}"
  exit 0
fi
if [[ "$MODE" == "uninstall" ]]; then
  uninstall_all "${HOME_OVERRIDE:-${HOME:?HOME not set and no --home given}}"
  exit 0
fi

if [[ -n "$DEST" ]]; then
  install_to "$DEST"
  exit 0
fi

BASE="${HOME_OVERRIDE:-${HOME:?HOME not set and no --home given}}"
found=0
for entry in "${AGENTS[@]}"; do
  name="${entry%%:*}"
  dir="${entry#*:}"
  if [[ -n "$WANT_AGENT" && "$name" != "$WANT_AGENT" ]]; then
    continue
  fi
  # install for an agent if its config dir exists, or it was explicitly asked
  if [[ -d "$BASE/${dir%%/*}" || "$name" == "$WANT_AGENT" ]]; then
    install_to "$BASE/$dir"
    found=1
  fi
done

if [[ "$found" -eq 0 ]]; then
  echo "no supported agent directories found under $BASE (or the agent name is unknown)."
  echo "install manually:  ./install.sh --dest <dir>   or  --agent <name>"
  echo "agents known: ${AGENTS[*]%%:*}"
  exit 1
fi
