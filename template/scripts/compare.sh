#!/bin/sh
# Run one trusted executable against two built trees. See docs/hardening.md.
set -eu
unset CDPATH

fail() {
    printf '%s\n' "$1" >&2
    exit 2
}

[ -n "${PROBE:-}" ] && [ -n "${BASE:-}" ] ||
    fail 'Usage: make compare BASE=../before PROBE=./probe [CANDIDATE=.]'
case $PROBE in
    /*) probe=$PROBE ;;
    *)  probe=$PWD/$PROBE ;;
esac
[ -f "$probe" ] && [ -x "$probe" ] || fail "Expected an executable probe at $probe"

directory() {
    case $1 in
        /*) cd -P "$1" ;;
        *)  cd -P "./$1" ;;
    esac && pwd -P
}
base=$(directory "$BASE") || fail "Cannot open baseline: $BASE"
candidate=$(directory "${CANDIDATE:-.}") || fail "Cannot open candidate: $CANDIDATE"
[ "$base" != "$candidate" ] || fail 'Use two distinct build directories.'

tmp=$(directory "${TMPDIR:-/tmp}") || fail 'Cannot open the temporary directory.'
scratch=$(mktemp -d "$tmp/compare.XXXXXXXX")
trap 'rm -rf "$scratch"' 0
trap 'exit 2' HUP INT TERM

observe() {
    mkdir "$scratch/$1-run"
    (
        cd "$scratch/$1-run" || exit 2
        HOME=$PWD TMPDIR=$PWD "$probe" "$2"
    ) > "$scratch/$1" || fail "$1 probe failed. Inspect its diagnostic above."
    grep -q '[^[:space:]]' "$scratch/$1" || fail "$1 probe produced no observations."
}

observe baseline "$base"
observe candidate "$candidate"
(cd "$scratch" && diff -u baseline candidate)
printf '%s\n' 'Observed behavior matched on the supplied cases.'
