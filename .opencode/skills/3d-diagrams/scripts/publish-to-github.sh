#!/usr/bin/env bash
#
# publish-to-github.sh
#
# Part of the "3D Diagrams" OpenCode skill.
#
# Creates a GitHub repository, pushes the listed diagram file(s), enables
# GitHub Pages, and prints the public URL(s).
#
# Usage:
#   ./scripts/publish-to-github.sh <repo-name> [diagram-file...]
#
# Prerequisites:
#   - git
#   - gh (GitHub CLI), authenticated:  gh auth login
#

set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <repo-name> [diagram-file...]" >&2
  exit 1
fi

REPO_NAME="$1"
shift
DIAGRAM_FILES=("$@")

if [[ ${#DIAGRAM_FILES[@]} -eq 0 ]]; then
  DIAGRAM_FILES=(.)
fi

command -v gh >/dev/null 2>&1 || { echo "error: 'gh' (GitHub CLI) is required" >&2; exit 1; }
command -v git >/dev/null 2>&1 || { echo "error: 'git' is required" >&2; exit 1; }

gh auth status >/dev/null 2>&1 || { echo "error: not authenticated with gh. Run: gh auth login" >&2; exit 1; }

echo "Creating GitHub repository: $REPO_NAME"
gh repo create "$REPO_NAME" --public --source=. --remote=origin --confirm >/dev/null

echo "Committing diagram files..."
git add -- "${DIAGRAM_FILES[@]}"
if ! git diff --cached --quiet; then
  git commit -m "Add 3D diagram files" >/dev/null
fi

echo "Pushing to GitHub..."
git branch -M main >/dev/null 2>&1 || true
git push -u origin main >/dev/null

echo "Enabling GitHub Pages..."
gh pages enable >/dev/null 2>&1 || echo "warning: could not auto-enable Pages; enable it manually in repo Settings > Pages"

USER=$(gh api user --jq '.login' 2>/dev/null || echo "unknown")
REPO_URL="https://github.com/$USER/$REPO_NAME"
PAGES_URL="https://$USER.github.io/$REPO_NAME/"

echo
echo "=== Published ==="
echo "Repository: $REPO_URL"
echo "Pages URL:  $PAGES_URL"
