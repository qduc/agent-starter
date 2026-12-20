.PHONY: help setup run build test check compare

help:
	@echo 'make setup  Prepare dependencies for this checkout'
	@echo 'make run    Start the main user workflow'
	@echo 'make build  Produce the artifact used by tests'
	@echo 'make test   Run behavioral tests'
	@echo 'make check  Run the same verification as CI'
	@echo 'make compare BASE=../before PROBE=./probe  Compare two builds'

# Replace these targets with real recipes as part of the first feature.
# Use a separate rule for each. Remove inapplicable targets and help lines.
setup run build test:
	@echo "make $@ is not configured. See README.md and edit Makefile." >&2
	@exit 1

# Keep artifact producers and consumers sequential even under make -j.
check:
	$(MAKE) build
	$(MAKE) test
	@if [ "$$REPLAY_SEPARATELY" != 1 ]; then sh scripts/replay.sh; fi

# Optional. Run from a trusted checkout with two independently built trees.
compare:
	@sh scripts/compare.sh
