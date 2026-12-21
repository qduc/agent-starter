#!/bin/sh
# Inspect staged paths and content before commit. Never echo matched secrets.
set -eu
unset CDPATH

fail() {
    printf '%s\n' "$1" >&2
    exit 2
}

git rev-parse --is-inside-work-tree >/dev/null 2>&1 || fail 'Run make guard inside a Git worktree.'

base=${GUARD_BASE:-}
if [ -n "$base" ]; then
    base=$(git rev-parse --verify --end-of-options "$base^{commit}") || fail "Invalid GUARD_BASE: $base"
elif git rev-parse --verify HEAD >/dev/null 2>&1; then
    base=HEAD
else
    base=4b825dc642cb6eb9a060e54bf8d69288fbee4904
fi

if [ -n "$(git ls-files -u)" ]; then
    fail 'Unmerged paths in index.'
fi

if ! git diff --cached --no-renames "$base" --check -- >/dev/null; then
    fail 'Whitespace or conflict markers: inspect git diff --cached --check'
fi

tmp=$(mktemp -d "${TMPDIR:-/tmp}/guard.XXXXXXXX")
trap 'rm -rf "$tmp"' 0
trap 'exit 2' HUP INT TERM

git -c core.quotepath=false diff --cached --no-renames --name-only --diff-filter=ACMT "$base" -- >"$tmp/names"

while IFS= read -r name; do
    [ -n "$name" ] || continue
    case "/$name/" in
        */.handoff/*|*/.worktrees/*|*/node_modules/*|*/__pycache__/*)
            fail "Private or generated path: $name" ;;
    esac
    base_name=${name##*/}
    case "$base_name" in
        *.pem|*.key|*.p12|*.dump|*.pyc|*.log|id_rsa|id_ed25519)
            fail "Private or generated path: $name" ;;
        *.example) ;;
        .env|.env.*|*.env|*.env.*)
            fail "Private or generated path: $name" ;;
    esac

    obj_type=$(git cat-file -t ":$name" 2>/dev/null) || fail "Cannot inspect staged object: $name"
    [ "$obj_type" = blob ] || fail "Unexpected non-file staged object: $name"
    size=$(git cat-file -s ":$name")
    if [ "$size" -gt 5242880 ]; then
        fail "Staged file exceeds 5 MiB: $name"
    fi

    if git cat-file blob ":$name" | grep -Eq -e '-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----|(^|[^A-Za-z0-9_-])(ghp_|github_pat_|sk-)[A-Za-z0-9_-]{32,}'; then
        fail "Possible credential in staged file: $name"
    fi
done <"$tmp/names"
