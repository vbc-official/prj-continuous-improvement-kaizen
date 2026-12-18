#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="447"
SKILL_SLUG="prj-continuous-improvement-kaizen"
REPO_URL="https://github.com/vbc-official/prj-continuous-improvement-kaizen.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Cycle Scope & Metrics" "Project/sprint timeframe plus objective metrics (cycle time, defects, missed SLAs)."
  printf '  - %s: %s\n' "Participant Group" "Core team members who executed the work (typically 4-10 people)."
  printf '  - %s: %s\n' "Prior Retro Actions" "Status of improvement experiments committed in the last retrospective."
  printf '  - %s: %s\n' "Session Format" "45-60 minute live or async-hybrid retrospective format."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Retrospective Board summary (data snapshot, clustered themes, vote counts)."
  printf '%s\n' "2. [ ] Root-cause notes (5-Whys) for top 1-2 friction points."
  printf '%s\n' "3. [ ] 1-2 Kaizen Experiment cards logged in the active team tracker with owners and review dates."
  printf '%s\n' "4. [ ] Prior-retro action closure log."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
