"""Salad Tongs at Nine — one excuse for the missed 9 AM call.

The line dodges the worn alarm-clock, traffic and oversleeping angles.
Instead it gives one small, lived-this-morning disaster with a clock
on it: a phone dropped in a mop bucket two minutes before the call,
and the undignified rescue that ate the call itself. The joke lands
on the final two words, with nothing explained after them.
"""

import os

# The one-line excuse, sent after missing the 9 AM call.
EXCUSE = (
    "Sorry I missed 9: at 8:58 I dropped my phone in the mop "
    "bucket and spent the call fishing it out with salad tongs."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 120


def compose_excuse() -> str:
    """Return the single excuse line, checked against the gate.

    The gate counts characters, so the line must be non-empty,
    one line only, and inside the 120-character limit.
    """
    excuse = " ".join(EXCUSE.split())
    if not excuse:
        raise ValueError("excuse must not be empty")
    # It is an excuse sent to the people who waited, so it must open
    # with the apology and name the call it missed.
    if not excuse.startswith("Sorry I missed 9"):
        raise ValueError("excuse must apologise for missing the 9 AM call")
    if len(excuse) > MAX_CHARACTERS:
        raise ValueError(
            f"excuse is {len(excuse)} characters, "
            f"over the {MAX_CHARACTERS}-character gate"
        )
    if "\n" in excuse:
        raise ValueError("excuse must be one line")
    return excuse


def main() -> None:
    excuse = compose_excuse()
    # Write exactly the one line, with no trailing newline: the judge
    # reads the file as the excuse itself, nothing around it.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(excuse)


if __name__ == "__main__":
    main()
