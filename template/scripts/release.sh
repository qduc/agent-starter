#!/bin/sh
# Rehearse setup and check from a clean git archive of HEAD with a scrubbed environment.
set -eu
unset CDPATH

fail() {
    printf '%s\n' "$1" >&2
    exit 2
}

git rev-parse --is-inside-work-tree >/dev/null 2>&1 ||
    fail 'Run make release-check inside a Git repository.'

root=$(git rev-parse --show-toplevel)
cd "$root"

if [ -n "$(git status --porcelain --untracked-files=normal)" ]; then
    fail 'Commit or clean working-tree changes first. Release checks run only on a clean HEAD.'
fi

rev=$(git rev-parse --verify HEAD 2>/dev/null) ||
    fail 'Need at least one commit on HEAD before running release checks.'

tmp=$(mktemp -d "${TMPDIR:-/tmp}/release-check.XXXXXXXX")
cleanup() {
    rm -rf "$tmp"
}
trap cleanup 0
trap 'exit 2' HUP INT TERM

mkdir "$tmp/src" "$tmp/home" "$tmp/tmp"
git archive --format=tar "$rev" | (cd "$tmp/src" && tar -xf -)

printf 'Rehearsing clean archive of %s\n' "$rev"
env -i \
    HOME="$tmp/home" \
    PATH="$PATH" \
    TMPDIR="$tmp/tmp" \
    sh -ec 'cd "$1" && make setup && make check' _ "$tmp/src"

printf 'Clean-HEAD release check passed for %s.\n' "$rev"
