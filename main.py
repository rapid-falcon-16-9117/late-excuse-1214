"""Emit the one-line late excuse for the make.fun contest."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm 47 minutes late \u2014 my daughter hid both my shoes "
    "under her bed so I'd stay and read page 112 for the ninth time."
)


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(configured) if configured else Path("/output")
    return base / "entry.txt"


def main() -> None:
    # Contest limit is 160 characters; fail loudly rather than submit
    # an over-length entry if the line is ever edited.
    assert 1 <= len(EXCUSE) <= 160, f"excuse is {len(EXCUSE)} chars, limit is 160"
    assert "\n" not in EXCUSE, "excuse must stay a single line"
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
