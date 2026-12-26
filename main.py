"""Write the umbrella's one-sentence excuse to entry.txt."""

import os
from pathlib import Path

# Final line, chosen by scorecard against the judge brief: the owner
# hops over the third puddle and swings the umbrella through it, so the
# snap is petty, almost reasonable, and the punchline lands last.
EXCUSE = (
    "I snapped at the third puddle because you hopped over it and "
    "swung me straight through it, and only one of us was wearing shoes."
)


def output_path() -> Path:
    """Return where the harness expects the entry text."""
    configured = os.environ.get("OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
