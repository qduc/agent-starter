"""Count whitespace-separated words in one argument."""

import argparse
from words import count

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("text")
args = parser.parse_args()
print(count(args.text))
