.PHONY: help setup run build test check

help:
	@echo 'make setup | run | build | test | check'

setup:
	@python3 --version

run: build
	@python3 dist/words.pyz 'hello world'

build:
	@mkdir -p dist
	@python3 -m zipapp src -o dist/words.pyz

test: build
	python3 -m unittest -v test_cli

check: test
	python3 -m unittest -v test_boundary
