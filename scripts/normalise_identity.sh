#!/usr/bin/env bash
# Normalise commit identity on main, after any push that did not carry it.
#
# The rule: every commit carries elsayedelmandoh <elsayedelmandoh7@gmail.com> in both the
# author and the committer field. A commit may arrive by any route, including through the
# GitHub web UI or API; this script enforces the rule on the result rather than on the method.
#
# Safe by construction:
# - it does nothing when every commit already carries the right identity, so it cannot loop
#   over commits it has already normalised;
# - it refuses to push if the commit count or the tree changed, so it cannot drop a commit;
# - it force-pushes with a lease on the exact old head, so a concurrent push blocks it.
#
# Usage: scripts/normalise_identity.sh [remote-url]
set -euo pipefail

REMOTE="${1:-${REMOTE:-git@github.com:elsayedelmandoh/arabic-multidialect-tts.git}}"
WANT_NAME="elsayedelmandoh"
WANT_EMAIL="elsayedelmandoh7@gmail.com"
WANT="$WANT_NAME <$WANT_EMAIL>|$WANT_NAME <$WANT_EMAIL>"

git fetch -q "$REMOTE" main
git merge --ff-only FETCH_HEAD >/dev/null 2>&1 || {
  echo "local main is not a fast-forward of the remote; resolve that by hand, not here" >&2
  exit 4
}

before_count=$(git rev-list --count HEAD)
old_head=$(git rev-parse HEAD)

bad=""
for commit in $(git rev-list --reverse HEAD); do
  if [ "$(git log -1 --format='%an <%ae>|%cn <%ce>' "$commit")" != "$WANT" ]; then
    bad="$commit"
    break
  fi
done

if [ -z "$bad" ]; then
  echo "clean: all $before_count commits carry $WANT_NAME <$WANT_EMAIL> in both fields"
  exit 0
fi

echo "normalising from $bad"
base=$(git rev-parse "$bad^" 2>/dev/null || true)
range="HEAD"
if [ -n "$base" ]; then range="$base..HEAD"; fi

FILTER_BRANCH_SQUELCH_WARNING=1 git filter-branch -f --env-filter "
export GIT_AUTHOR_NAME='$WANT_NAME'
export GIT_AUTHOR_EMAIL='$WANT_EMAIL'
export GIT_COMMITTER_NAME='$WANT_NAME'
export GIT_COMMITTER_EMAIL='$WANT_EMAIL'
" -- "$range" >/dev/null

after_count=$(git rev-list --count HEAD)
if [ "$after_count" != "$before_count" ]; then
  echo "STOP: commit count changed ($before_count -> $after_count); nothing pushed" >&2
  exit 2
fi
if ! git diff --quiet "$old_head" HEAD; then
  echo "STOP: tree changed during the rewrite; nothing pushed" >&2
  exit 3
fi

git push --force-with-lease=main:"$old_head" "$REMOTE" main:main
echo "normalised and pushed: $old_head -> $(git rev-parse --short HEAD)"
