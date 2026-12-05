"""One-line prediction: what Bitcoin and AI agents do next week.

Writes a single original sentence to /output/entry.txt.
Pure Python 3 standard library, deterministic, no network, no randomness.
"""

import os
import stat

ENTRY = (
    "Next week Bitcoin claws back above $70,000 while AI agents, drunk on "
    "their own hype, quietly sell the top and blame the whole thing on a "
    "hallucination."
)


def main() -> None:
    # Gate: the entry must be a single line of 1-280 characters. A sentence
    # outside that range is invalid for the bounty, so fail loudly instead
    # of writing a bad entry.
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit(
            f"entry must be 1-280 chars, got {len(ENTRY)}"
        )
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
