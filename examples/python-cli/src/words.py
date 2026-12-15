"""Count whitespace-separated words independently of the command line."""


def count(text):
    """Return the number of runs of non-whitespace characters."""
    return len(text.split())
