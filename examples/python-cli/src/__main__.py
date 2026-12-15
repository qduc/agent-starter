"""Count whitespace-separated words in one argument."""

import argparse

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("text")
args = parser.parse_args()
print(len(args.text.split()))
