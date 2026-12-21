#!/bin/sh
# Record and verify a source-freshness receipt for make check.
set -eu
unset CDPATH

fail() {
    printf '%s\n' "$1" >&2
    exit 2
}

hash_stream() {
    if command -v sha256sum >/dev/null 2>&1; then
        sha256sum | awk '{print $1}'
    elif command -v shasum >/dev/null 2>&1; then
        shasum -a 256 | awk '{print $1}'
    else
        cksum | awk '{print $1 "-" $2}'
    fi
}

fingerprint() {
    tmp=$(mktemp -d "${TMPDIR:-/tmp}/receipt.XXXXXXXX")
    trap 'rm -rf "$tmp"' 0
    if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
        git -c core.quotepath=false ls-files -co --exclude-standard | LC_ALL=C sort -u >"$tmp/files"
    else
        find . \
            \( -path './.git' -o -path './.handoff' -o -path './.worktrees' \) -prune -o \
            -type f -print | sed 's|^\./||' | LC_ALL=C sort >"$tmp/files"
    fi
    while IFS= read -r path; do
        [ -n "$path" ] || continue
        case "/$path/" in
            */.handoff/*|*/.worktrees/*|*/.git/*) continue ;;
        esac
        if [ -L "$path" ]; then
            target=$(readlink "$path")
            printf 'L %s -> %s\n' "$path" "$target"
        elif [ -f "$path" ]; then
            mode=0
            [ -x "$path" ] && mode=1
            digest=$(hash_stream <"$path")
            printf 'F %s %s %s\n' "$mode" "$digest" "$path"
        fi
    done <"$tmp/files" | hash_stream
    rm -rf "$tmp"
    trap - 0
}

current_revision() {
    git rev-parse --verify HEAD 2>/dev/null || printf 'none\n'
}

receipt_file=.handoff/check.receipt

case "${1:-}" in
    fingerprint)
        fingerprint
        ;;
    run)
        shift
        [ "${1:-}" = -- ] && shift
        [ "$#" -gt 0 ] || fail 'Usage: sh scripts/receipt.sh run -- <command...>'
        rm -f "$receipt_file"
        before=$(fingerprint)
        "$@"
        after=$(fingerprint)
        [ "$before" = "$after" ] || fail 'STALE: checkout changed during check.'
        mkdir -p .handoff
        rev=$(current_revision)
        printf 'revision=%s\nsource=%s\n' "$rev" "$after" >"$receipt_file"
        ;;
    verify)
        [ -f "$receipt_file" ] || fail 'Missing check receipt. Run make check.'
        saved_rev=$(awk -F= '$1=="revision"{print $2}' "$receipt_file")
        saved_src=$(awk -F= '$1=="source"{print $2}' "$receipt_file")
        now_src=$(fingerprint)
        [ -n "$saved_src" ] && [ "$saved_src" = "$now_src" ] ||
            fail 'Stale check receipt: source changed since make check.'
        now_rev=$(current_revision)
        if [ "$now_rev" != none ] && [ "$saved_rev" != "$now_rev" ]; then
            parent=$(git rev-parse --verify HEAD^ 2>/dev/null || printf '')
            if [ "$saved_rev" != "$parent" ]; then
                fail 'Stale check receipt: commit changed since make check.'
            fi
        fi
        printf '%s\n' 'Check receipt matches current source.'
        ;;
    *)
        fail 'Usage: sh scripts/receipt.sh {fingerprint|run -- <cmd>|verify}'
        ;;
esac
