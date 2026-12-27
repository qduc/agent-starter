## Summary

<!-- What changed for the user and what must remain unchanged. -->

## Evidence

<!-- Paste the canonical check command and raw output from a real (non-mocked)
     boundary run (built entry point, integration test, contract check or
     smoke test). Do not substitute mocked unit-test output for boundary proof. -->

- **Canonical check:** `make check` (`sh scripts/receipt.sh verify`)
- **Real boundary run:**
  ```text
  $ <command>
  <raw output>
  ```
- **Negative control:** <!-- How you confirmed the check fails when the bug is present. -->
- **Unverified gaps / production risks:** <!-- None, or what the environment prevented verifying and what could still break. -->

## Checklist

- [ ] Canonical `make check` passed on the final commit with a fresh receipt
- [ ] Failure boundaries (DB, network, filesystem, serialization, subprocesses, external APIs) were not mocked away to pass
- [ ] Test diff checked for brittle change-detector tests or mock-call-count assertions
- [ ] Independent verifier pass completed (if high-impact or cross-cutting)
