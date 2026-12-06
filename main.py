"""Hot Take: one line, one unhedged sentence about AI coding agents.

Writes the entry to /output/entry.txt (created if missing).
Stdlib only.
"""

import os

TAKE = (
    "The engineer who merges an AI agent's pull request without "
    "reading the diff has not delegated their job, they have "
    "resigned from it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAKE)


if __name__ == "__main__":
    main()
