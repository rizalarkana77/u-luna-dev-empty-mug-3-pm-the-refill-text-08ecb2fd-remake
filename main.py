# SPDX-License-Identifier: MIT
"""One refill text from an empty desk mug at 3 PM.

The mug has kept receipts. All day its owner has hydrated
everything else in the office -- the plant got watered, a
coworker got refilled, even the inbox got refreshed twice --
while the one actual cup on the desk sits empty. So the mug
texts the only verdict that fits, and ends on the ask.
"""

import os
import sys

LIMIT = 159

# The beats of the text, in the order the mug sends them.
TIMESTAMP = "3pm."
RECEIPTS = ("you've watered the plant, refilled your coworker, "
            "and refreshed your inbox twice.")
VERDICT = "i'm the actual cup here. please act accordingly."
ASK = "refill?"


def build_text() -> str:
    """Assemble timestamp, receipts, verdict, and the ask."""
    return f"{TIMESTAMP} {RECEIPTS} {VERDICT} {ASK}"


def validate(text: str) -> str:
    """Enforce the gate: one text, within the limit, beats intact."""
    if "\n" in text or "\r" in text:
        raise ValueError("one text message only")
    if not 0 < len(text) <= LIMIT:
        raise ValueError(f"length {len(text)} outside 1..{LIMIT}")
    if "http" in text or "@" in text:
        raise ValueError("no links or handles")
    for beat in (TIMESTAMP, RECEIPTS, VERDICT, ASK):
        if beat not in text:
            raise ValueError(f"beat missing from text: {beat}")
    if text != text.lower():
        raise ValueError("a 3 PM mug texts in lowercase, not captions")
    if "refill" not in text:
        raise ValueError("the mug must beg for a refill")
    if not text.endswith("refill?"):
        raise ValueError("the ask must land in the last word")
    return text


def main() -> int:
    text = validate(build_text())
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(f"wrote {len(text)}/{LIMIT} chars to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
