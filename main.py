#!/usr/bin/env python3
"""Entry for the make.fun bounty "Your Session Has Expired: The One-Line
Version That Hurts".

The program writes exactly one line to /output/entry.txt: the familiar
"your session has expired, please log in again" notice, rewritten so it
stings. The line must stay within the bounty's 199-character budget.
"""

from pathlib import Path

NOTICE_TEXT = (
    "Your session has expired: nothing was saved, the code went to an "
    "old email, and the login page is acting like you two have never met."
)
CHAR_BUDGET = 199
OUTPUT_FILE = Path("/output/entry.txt")


def inspect_notice(text: str) -> None:
    """Reject anything the sealed scorer would call invalid."""
    if not text.strip():
        raise ValueError("the notice is empty or only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("the notice must fit on a single line")
    if len(text) > CHAR_BUDGET:
        raise ValueError(
            f"the notice runs {len(text)} characters, over the "
            f"{CHAR_BUDGET}-character budget"
        )
    if text != text.strip():
        raise ValueError("the notice carries stray leading or trailing space")
    if text[-1] not in ".!?":
        raise ValueError("the notice should land on closing punctuation")


def emit_notice(text: str, destination: Path) -> None:
    """Write the notice as UTF-8 with no trailing newline."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")


def main() -> int:
    inspect_notice(NOTICE_TEXT)
    emit_notice(NOTICE_TEXT, OUTPUT_FILE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
