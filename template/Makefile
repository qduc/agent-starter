.PHONY: help setup run build test check guard hooks evidence release-check compare

help:
	@echo 'make setup          Prepare dependencies for this checkout'
	@echo 'make run            Start the main user workflow'
	@echo 'make build          Produce the artifact used by tests'
	@echo 'make test           Run behavioral tests'
	@echo 'make check          Run the same verification as CI and record a freshness receipt'
	@echo 'make guard          Check staged paths and content (make hooks enables on commit)'
	@echo 'make evidence       Validate the latest acceptance evidence against current source'
	@echo 'make release-check  Rehearse setup and check from a clean git archive of HEAD'
	@echo 'make compare BASE=../before PROBE=./probe  Compare two builds'

# Replace these targets with real recipes as part of the first feature.
# Use a separate rule for each. Remove inapplicable targets and help lines.
setup run build test:
	@echo "make $@ is not configured. See README.md and edit Makefile." >&2
	@exit 1

# Keep artifact producers and consumers sequential even under make -j.
check:
	@sh scripts/receipt.sh run -- sh -ec '$(MAKE) build && $(MAKE) test && if [ "$${REPLAY_SEPARATELY:-}" != 1 ]; then sh scripts/replay.sh; fi'

guard:
	@sh scripts/guard.sh

hooks:
	@set -eu; existing=$$(git config --get core.hooksPath || :); \
	if [ "$$existing" = .githooks ]; then chmod +x .githooks/pre-commit; exit 0; fi; \
	if [ -n "$$existing" ]; then \
	  echo 'Existing hooksPath found; integrate make guard manually.' >&2; exit 1; fi; \
	common=$$(git rev-parse --git-common-dir); \
	for f in "$$common"/hooks/*; do \
	  case "$$f" in *.sample) continue ;; esac; \
	  if [ -f "$$f" ] && [ -x "$$f" ]; then \
	    echo 'Existing hooks found; integrate make guard manually.' >&2; exit 1; fi; \
	done; \
	chmod +x .githooks/pre-commit; \
	git config --local core.hooksPath .githooks

evidence:
	@sh scripts/evidence.sh verify

release-check:
	@sh scripts/release.sh

# Optional. Run from a trusted checkout with two independently built trees.
compare:
	@sh scripts/compare.sh
