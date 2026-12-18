#!/usr/bin/env bash
# Print the Python files changed on this branch (committed or not), plus untracked ones.
# Base branch: $BASE_REF, default origin/main; falls back to HEAD if it can't be found.
set -euo pipefail
base=$(git merge-base HEAD "${BASE_REF:-origin/main}" 2>/dev/null || git rev-parse HEAD)
{
    git diff --name-only --diff-filter=d "$base" -- '*.py'
    git ls-files --others --exclude-standard -- '*.py'
} | sort -u
