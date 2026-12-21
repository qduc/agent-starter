#!/bin/sh
# Record and verify contract-bound, checksummed acceptance evidence under .handoff/.
set -eu
unset CDPATH

fail() {
    printf '%s\n' "$1" >&2
    exit 2
}

hash_file() {
    if command -v sha256sum >/dev/null 2>&1; then
        sha256sum "$1" | awk '{print $1}'
    elif command -v shasum >/dev/null 2>&1; then
        shasum -a 256 "$1" | awk '{print $1}'
    else
        cksum "$1" | awk '{print $1 "-" $2}'
    fi
}

current_revision() {
    git rev-parse --verify HEAD 2>/dev/null || printf 'none\n'
}

current_dirty() {
    if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
        if [ -n "$(git status --porcelain --untracked-files=normal)" ]; then
            printf 'true\n'
        else
            printf 'false\n'
        fi
    else
        printf 'unknown\n'
    fi
}

parse_contract_ids() {
    awk '
        /^[[:space:]]*($|#)/ { next }
        NF < 2 { print "INVALID" > "/dev/stderr"; exit 2 }
        seen[$1]++ { print "DUPLICATE:" $1 > "/dev/stderr"; exit 2 }
        { print $1 }
    ' "$1"
}

latest_file=.handoff/evidence.latest

case "${1:-}" in
    start)
        contract=${2:-}
        [ -n "$contract" ] && [ -f "$contract" ] ||
            fail 'Usage: sh scripts/evidence.sh start <contract-file>'
        ids=$(parse_contract_ids "$contract") ||
            fail "Invalid or duplicate step ID in contract: $contract"
        [ -n "$ids" ] || fail "Empty acceptance contract: $contract"

        mkdir -p .handoff
        run_dir=$(mktemp -d ".handoff/evidence-XXXXXXXX")
        cp "$contract" "$run_dir/contract.txt"
        : >"$run_dir/steps.log"
        : >"$run_dir/artifacts.list"
        rev=$(current_revision)
        dirty=$(current_dirty)
        src=$(sh scripts/receipt.sh fingerprint)
        printf 'revision=%s\ndirty=%s\nsource=%s\n' "$rev" "$dirty" "$src" >"$run_dir/build.meta"
        printf '%s\n' "$run_dir"
        ;;

    pass)
        run_dir=${2:-}
        step_id=${3:-}
        artifact=${4:-}
        [ -n "$run_dir" ] && [ -d "$run_dir" ] && [ -n "$step_id" ] ||
            fail 'Usage: sh scripts/evidence.sh pass <run-dir> <step-id> [artifact-file]'
        [ -f "$run_dir/contract.txt" ] && [ -f "$run_dir/steps.log" ] ||
            fail "Not an initialized evidence directory: $run_dir"

        done_count=$(wc -l <"$run_dir/steps.log" | tr -d ' ')
        next_index=$((done_count + 1))
        expected_id=$(parse_contract_ids "$run_dir/contract.txt" | awk -v n="$next_index" 'NR==n {print; exit}')
        [ "$step_id" = "$expected_id" ] ||
            fail "Unexpected acceptance step: got '$step_id', expected '${expected_id:-<none>}'"

        art_name=
        if [ -n "$artifact" ]; then
            [ -f "$artifact" ] || fail "Missing artifact file: $artifact"
            art_name=${artifact##*/}
            case "$art_name" in
                build.meta|contract.txt|steps.log|artifacts.list|manifest.sha256|status|report.md)
                    fail "Reserved evidence filename: $art_name" ;;
            esac
            cp "$artifact" "$run_dir/$art_name"
            printf '%s\n' "$art_name" >>"$run_dir/artifacts.list"
        fi
        printf '%s\t%s\n' "$step_id" "$art_name" >>"$run_dir/steps.log"
        ;;

    finish)
        run_dir=${2:-}
        [ -n "$run_dir" ] && [ -d "$run_dir" ] && [ -f "$run_dir/contract.txt" ] ||
            fail 'Usage: sh scripts/evidence.sh finish <run-dir>'

        expected_count=$(parse_contract_ids "$run_dir/contract.txt" | wc -l | tr -d ' ')
        passed_count=$(wc -l <"$run_dir/steps.log" | tr -d ' ')
        if [ "$passed_count" -eq "$expected_count" ] && [ "$expected_count" -gt 0 ]; then
            status=VERIFIED
        else
            status=FAILED
        fi
        printf '%s\n' "$status" >"$run_dir/status"

        rev=$(awk -F= '$1=="revision"{print $2}' "$run_dir/build.meta")
        dirty=$(awk -F= '$1=="dirty"{print $2}' "$run_dir/build.meta")
        src=$(awk -F= '$1=="source"{print $2}' "$run_dir/build.meta")
        {
            printf '# Acceptance Evidence: %s (%s/%s)\n\n' "$status" "$passed_count" "$expected_count"
            printf -- '- Revision: `%s` (dirty: `%s`)\n' "$rev" "$dirty"
            printf -- '- Source: `%s`\n\n' "$src"
            printf '## Recorded steps\n\n'
            while IFS='	' read -r sid art; do
                [ -n "$sid" ] || continue
                if [ -n "$art" ]; then
                    printf -- '- [x] `%s` (%s)\n' "$sid" "$art"
                else
                    printf -- '- [x] `%s`\n' "$sid"
                fi
            done <"$run_dir/steps.log"
        } >"$run_dir/report.md"

        : >"$run_dir/manifest.sha256"
        for name in build.meta contract.txt steps.log status report.md; do
            printf '%s  %s\n' "$(hash_file "$run_dir/$name")" "$name" >>"$run_dir/manifest.sha256"
        done
        while IFS= read -r art; do
            [ -n "$art" ] || continue
            printf '%s  %s\n' "$(hash_file "$run_dir/$art")" "$art" >>"$run_dir/manifest.sha256"
        done <"$run_dir/artifacts.list"

        mkdir -p .handoff
        printf '%s\n' "$run_dir" >"$latest_file"
        printf '%s: %s/%s outcomes · %s/report.md\n' "$status" "$passed_count" "$expected_count" "$run_dir"
        [ "$status" = VERIFIED ] || exit 1
        ;;

    verify)
        [ -f "$latest_file" ] || fail 'No completed evidence run. Run your acceptance verification first.'
        run_dir=$(cat "$latest_file")
        [ -d "$run_dir" ] && [ -f "$run_dir/manifest.sha256" ] ||
            fail "Missing evidence directory or manifest: $run_dir"

        while IFS= read -r line; do
            [ -n "$line" ] || continue
            expected_hash=${line%%  *}
            name=${line#*  }
            [ -f "$run_dir/$name" ] || fail "Missing evidence file: $name"
            actual_hash=$(hash_file "$run_dir/$name")
            [ "$actual_hash" = "$expected_hash" ] || fail "Changed evidence: $name"
        done <"$run_dir/manifest.sha256"

        status=$(cat "$run_dir/status")
        [ "$status" = VERIFIED ] || fail "FAILED: see $run_dir/report.md for unproven outcomes."

        expected_ids=$(parse_contract_ids "$run_dir/contract.txt")
        actual_ids=$(awk -F '\t' '{print $1}' "$run_dir/steps.log")
        [ "$expected_ids" = "$actual_ids" ] || fail 'Incomplete acceptance contract.'

        saved_src=$(awk -F= '$1=="source"{print $2}' "$run_dir/build.meta")
        saved_rev=$(awk -F= '$1=="revision"{print $2}' "$run_dir/build.meta")
        now_src=$(sh scripts/receipt.sh fingerprint)
        now_rev=$(current_revision)
        if [ "$saved_src" != "$now_src" ] || [ "$saved_rev" != "$now_rev" ]; then
            fail 'STALE: checkout changed since this evidence run.'
        fi

        count=$(printf '%s\n' "$actual_ids" | wc -l | tr -d ' ')
        printf 'VERIFIED: %s outcomes · %s/report.md\n' "$count" "$run_dir"
        ;;

    *)
        fail 'Usage: sh scripts/evidence.sh {start <contract>|pass <dir> <id> [artifact]|finish <dir>|verify}'
        ;;
esac
