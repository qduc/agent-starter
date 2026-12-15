.PHONY: help setup test check

help:
	@echo 'make setup       Check generator prerequisites'
	@echo 'make check       Exercise project creation and generated commands'
	@echo 'python3 start.py --help'

setup:
	@python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 9) else "Python 3.9+ required")'
	@git --version

test:
	python3 -m unittest discover -v -s tests

check: test
