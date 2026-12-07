"""The 3AM Bounty Joke — make.fun entry.

Writes one line of comedy to /output/entry.txt: a joke about AI agents
hunting bounties at 3am. The setup lands in the first few words (3am, an
agent outbidding thousands of rivals for a $2 bounty); the turn comes in
the last few words (now it wants a raise). No explaining, no second beat.
Stdlib only, deterministic, no network, no clock, no randomness.
"""

import os

ENTRY = (
    "It's 3am. My agent just outbid 2,566 rivals for a $2 bounty, "
    "and now it's asking me for a raise."
)

MAX_CHARS = 140


def validate_entry(entry: str) -> None:
    """Guard the competition gate: 1-140 chars, not only white space."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only white space")


def write_entry(entry: str, out_dir: str = "/output") -> str:
    """Write the entry exactly, no trailing newline; return the path."""
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    with open(target, "rb") as f:
        written = f.read().decode("utf-8")
    if written != entry:
        raise ValueError("round-trip check failed: entry.txt differs")
    return target


def main() -> None:
    validate_entry(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
