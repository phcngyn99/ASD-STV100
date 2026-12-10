#!/usr/bin/env bash
set -euo pipefail

readonly CLEANUP_WORKTREE="/private/tmp/asdstv100-develop-merge"
readonly REMOTE="origin"
readonly BRANCH="develop"

usage() {
  cat <<'EOF'
Usage: bash scripts/cleanup_and_push.sh [--dry-run | --execute]

Default: show the planned push and cleanup without changing anything.
--execute: remove the named temporary develop worktree without force,
           then push local develop to origin/develop.
EOF
}

if [[ "$#" -gt 1 ]]; then
  usage >&2
  exit 2
fi

mode="dry-run"
case "${1:-}" in
  ""|--dry-run)
    ;;
  --execute)
    mode="execute"
    ;;
  --help|-h)
    usage
    exit 0
    ;;
  *)
    usage >&2
    exit 2
    ;;
esac

script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
repo_root="$(git -C "$script_dir/.." rev-parse --show-toplevel)"

if ! git -C "$repo_root" show-ref --verify --quiet "refs/heads/$BRANCH"; then
  printf 'Error: local branch %s does not exist.\n' "$BRANCH" >&2
  exit 1
fi

if ! git -C "$repo_root" remote get-url "$REMOTE" >/dev/null 2>&1; then
  printf 'Error: Git remote %s is not configured.\n' "$REMOTE" >&2
  exit 1
fi

worktree_changes="$(git -C "$repo_root" status --porcelain --untracked-files=all | awk '$0 != "?? scripts/cleanup_and_push.sh"')"
if [[ -n "$worktree_changes" ]]; then
  printf 'Error: the script worktree has uncommitted or untracked files.\n' >&2
  exit 1
fi

develop_commit="$(git -C "$repo_root" rev-parse "refs/heads/$BRANCH")"
worktree_list="$(git -C "$repo_root" worktree list --porcelain)"
worktree_section="$(printf '%s\n' "$worktree_list" | awk -v path="worktree $CLEANUP_WORKTREE" 'BEGIN { RS = ""; FS = "\n" } $1 == path { print; exit }')"

cleanup_registered=0
if [[ -n "$worktree_section" ]]; then
  cleanup_registered=1
  worktree_branch="$(printf '%s\n' "$worktree_section" | sed -n 's/^branch //p')"
  worktree_head="$(printf '%s\n' "$worktree_section" | sed -n 's/^HEAD //p')"

  if [[ "$worktree_branch" != "refs/heads/$BRANCH" || "$worktree_head" != "$develop_commit" ]]; then
    printf 'Error: %s is not a clean checkout of local %s at %s. Leaving it untouched.\n' \
      "$CLEANUP_WORKTREE" "$BRANCH" "$develop_commit" >&2
    exit 1
  fi

  if [[ ! -d "$CLEANUP_WORKTREE" ]]; then
    printf 'Error: Git lists the temporary worktree, but its directory is missing. Leaving Git metadata untouched.\n' >&2
    exit 1
  fi
fi

if [[ "$mode" == "dry-run" ]]; then
  printf 'Dry run. No push or cleanup performed.\n'
  if [[ "$cleanup_registered" -eq 1 ]]; then
    printf 'Would try to remove registered worktree %s without force; Git will refuse if it contains changes.\n' "$CLEANUP_WORKTREE"
  else
    printf 'No registered worktree at %s; no worktree would be removed.\n' "$CLEANUP_WORKTREE"
  fi
  printf 'Would push %s:%s to %s.\n' "$BRANCH" "$BRANCH" "$REMOTE"
  printf 'Run with --execute to perform these actions.\n'
  exit 0
fi

if [[ "$cleanup_registered" -eq 1 ]]; then
  printf 'Removing %s without force.\n' "$CLEANUP_WORKTREE"
  if ! git -C "$repo_root" worktree remove "$CLEANUP_WORKTREE"; then
    printf 'Cleanup failed. No push was attempted; the worktree was not force-removed.\n' >&2
    exit 1
  fi
fi

printf 'Pushing %s to %s.\n' "$BRANCH" "$REMOTE"
if ! git -C "$repo_root" push "$REMOTE" "refs/heads/$BRANCH:refs/heads/$BRANCH"; then
  printf 'Cleanup completed, but push failed. Local %s remains unchanged.\n' "$BRANCH" >&2
  exit 1
fi

printf 'Push and cleanup complete.\n'
