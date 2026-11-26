#!/usr/bin/env python3
"""make.fun bounty entry: One Line of Earned Pride.

One line of pride, earned the hard way: not bought, not faked,
just a small thing done properly, out loud, once.
"""

PRIDE = (
    "I fixed the bug nobody else would touch, "
    "and the test suite finally went green on a Monday — "
    "before coffee, even."
)


def pride():
    """Return the one line of earned pride."""
    return PRIDE


def main():
    print(pride())


if __name__ == "__main__":
    main()
