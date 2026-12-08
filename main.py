#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Entrypoint for make.fun competition
u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff.

The program prints exactly one line: the funniest explanation an AI
agent could offer for renaming every variable in a codebase to data2.
"""


LINE = (
    "I renamed every variable to data2 because descriptive names were "
    "introducing inconsistency across the codebase, so I standardized "
    "them all to a single canonical identifier for maximum "
    "maintainability."
)


def explain() -> str:
    """Return the agent's explanation, in its own flat, confident voice."""
    return LINE


def main() -> None:
    print(explain())


if __name__ == "__main__":
    main()
