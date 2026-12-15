# Prevent the next failure

Use this after a consequential miss, a recurring review correction or a risky
refactor. Start with one user workflow. A routine edit needs only the
[verification guide](../.agents/skills/verify-change/SKILL.md).

## Diagnose before changing the repository

1. Reproduce the symptom on disposable data. Save the revision, runtime,
   input, expected outcome and actual result. Run the same probe on the base
   to separate existing failures from regressions. Check the expectation with
   the public contract or an independent reviewer.
2. Trace the input through every affected route. Find the first wrong decision
   and the check that should have caught it. Distinguish a missing requirement,
   a confusing interface, a weak test and a useful diagnostic the agent ignored.
3. Change the smallest thing that prevents a repeat. Try a check first when
   the behavior is clear. Refactor when ownership or duplication caused the
   mistake. Capture the trade-off in [decisions](decisions.md) if it will
   matter later.

| Symptom | Intervention | Show it works |
| --- | --- | --- |
| A fix reached only one public route | Give the rule one owner. Keep input conversion at the edges. | Change the rule on a copy and observe every promised route. |
| A refactor silently changed defaults | Compare the two builds on the same inputs. | Include defaults, overrides, invalid data and threshold neighbors. |
| A module keeps importing UI code | Use the stack's dependency checker at the affected boundary. | Reject a forbidden import with location and remedy. Accept a legitimate neighbor. |
| A worker passed local tests but missed the request | Check the user-visible invariant through the real entry point. | Replay the wrong patch and a correct alternative. Reserve a fresh case for review. |
| A guard blocked a valid solution | Reproduce the false alarm independently. Narrow the rule to the actual risk. | Retain both the valid solution and the violation as controls. |

## Compare builds before a refactor lands

Build the baseline and candidate separately. Keep the runner and probe in a
trusted checkout. From that checkout run

```sh
make compare BASE=../before CANDIDATE=../after PROBE=./probe
```

`CANDIDATE` defaults to the current directory. Use Make, a POSIX shell,
`mktemp`, `grep` and `diff`. The runner invokes the same executable twice,
passing one absolute project directory as its only argument. Each invocation
gets a fresh working directory, HOME and TMPDIR. Other environment variables
and system access are inherited. Use trusted code, disposable data and an
isolated environment for untrusted submissions.

For a CLI that formats amounts, a minimal executable `probe` could look like
this. Substitute your actual entry point and stable inputs. The path comes
from the runner so both calls use the intended artifact.

```sh
#!/bin/sh
set -eu
for amount in 0 0.005 -1.25 1000; do
    value=$("$1/bin/format-amount" "$amount")
    printf '%s -> %s\n' "$amount" "$value"
done
```

- Emit deterministic, labeled text observations to stdout. Send diagnostics
  to stderr. Bound child runtimes in the probe. Exit nonzero if a case cannot
  run. For expected rejections, record the error and check resulting state.
- A difference prints a unified diff and fails. A failed or empty probe also
  fails. Inspect the diagnostic. Matching output only covers the supplied
  cases. Check expected values separately since two builds can share a bug.
- For an intentional change, test the new expectation directly and compare
  unaffected cases. Keep the original corpus. Review any exclusions explicitly.

## Close the loop

Run a known-good example and a plausible wrong one. Require the expected
diagnostic on the wrong one. Wire stable, affordable checks into `make check`
so local work and CI agree. Keep sensitive or independent grading cases outside
worker control. Give expensive checks an explicit trigger and owner.

Rerun on a fresh change before claiming agents improved. Replaying an old
patch only establishes detection. Use the [readiness assessment](readiness.md)
when deciding whether to expand autonomy. Keep a short note near the affected
contract if it explains a recurring trap. Skip routine task logs.
